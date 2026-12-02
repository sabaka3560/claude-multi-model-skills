#!/usr/bin/env python3
"""PASS scorer: exact, reproducible arithmetic for the pass-icp-research skill.

Input  (JSON file or stdin):
{
  "weights": {"pain": 0.35, "access": 0.25, "speed": 0.25, "spread": 0.15},   # optional
  "custom_scenario": {"name": "founder", "weights": {...}},                     # optional
  "segments": [
    {"id": "S1", "label": "...",
     "dimensions": {"pain":   {"score": 8, "confidence": "high"},
                    "access": {"score": 7, "confidence": "medium"},
                    "speed":  {"score": 8, "confidence": "medium"},
                    "spread": {"score": null, "confidence": "unknown"}},
     "gates": {"product_fit": "pass", "buyer": "pass", "constraints": "unknown", "economics": "pass"},
     "contradiction": false}
  ]
}
Output: JSON with per-segment score, bounds, coverage, confidence, verdict, plus scenario ranks,
rank reversals and near ties. Use --table for a readable summary.
"""
import json
import sys

DIMS = ["pain", "access", "speed", "spread"]
DEFAULT = {"pain": 0.35, "access": 0.25, "speed": 0.25, "spread": 0.15}
SCENARIOS = {
    "default": DEFAULT,
    "equal": {"pain": 0.25, "access": 0.25, "speed": 0.25, "spread": 0.25},
    "urgency_first": {"pain": 0.45, "access": 0.20, "speed": 0.25, "spread": 0.10},
    "distribution_first": {"pain": 0.30, "access": 0.35, "speed": 0.20, "spread": 0.15},
}
WIDTH = {"high": 1, "medium": 2, "low": 3}

for _stream in (sys.stdout, sys.stderr):  # Windows consoles default to cp1252; never crash on ₹ or emoji
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass



def check_weights(w):
    if any(w[d] < 0 for d in DIMS) or abs(sum(w[d] for d in DIMS) - 1) > 1e-9:
        raise SystemExit(f"Weights must be non-negative and sum to 1: {w}")


def bounds(dim):
    s, c = dim.get("score"), (dim.get("confidence") or "unknown").lower()
    if s is None or c == "unknown":
        return None, 0, 10
    w = dim.get("width", WIDTH.get(c, 3))  # caller may widen for conflicting evidence
    return s, max(0, s - w), min(10, s + w)


def total(vals, w):
    return 10 * sum(w[d] * vals[d] for d in DIMS)


def overall_confidence(dims, gates):
    conf = {d: (dims[d].get("confidence") or "unknown").lower() if dims[d].get("score") is not None else "unknown" for d in DIMS}
    gate_unknown = any(v == "unknown" for v in gates.values())
    weak = [d for d in DIMS if conf[d] in ("low", "unknown")]
    if conf["pain"] in ("low", "unknown") or conf["access"] in ("low", "unknown") or gate_unknown or len(weak) >= 2:
        return "low"
    if conf["pain"] == "high" and conf["access"] == "high" and all(conf[d] in ("high", "medium") for d in DIMS):
        return "high"
    return "medium"


def score_segment(seg, w):
    dims = {d: seg.get("dimensions", {}).get(d, {"score": None, "confidence": "unknown"}) for d in DIMS}
    pt, lo, hi = {}, {}, {}
    for d in DIMS:
        pt[d], lo[d], hi[d] = bounds(dims[d])
    known = all(pt[d] is not None for d in DIMS)
    return {
        "score": round(total(pt, w), 2) if known else None,
        "lower": round(total(lo, w), 2),
        "upper": round(total(hi, w), 2),
        "coverage_pct": round(100 * sum(w[d] for d in DIMS if pt[d] is not None), 1),
        "points": pt,
    }


def verdict(seg, res, conf, stable_wins):
    gates = seg.get("gates", {})
    if any(v == "fail" for v in gates.values()):
        return "deprioritize", "a feasibility gate failed"
    if res["score"] is None:
        return ("insufficient_evidence" if res["coverage_pct"] < 60 else "provisional"), "at least one dimension unknown"
    p, a = res["points"]["pain"], res["points"]["access"]
    ok = (all(v == "pass" for v in gates.values()) and p >= 7 and a >= 6 and res["score"] >= 70
          and conf in ("medium", "high") and stable_wins >= 3 and not seg.get("contradiction"))
    if ok:
        return "recommend_for_validation", "meets all thresholds and leads in >=3 of 4 standard scenarios"
    if any(v == "unknown" for v in gates.values()):
        return "provisional", "a gate is unknown"
    reasons = [r for r, bad in (("pain<7", p < 7), ("access<6", a < 6), ("score<70", res["score"] < 70),
                                ("low confidence", conf == "low"), ("lead not stable", stable_wins < 3),
                                ("unresolved contradiction", bool(seg.get("contradiction")))) if bad]
    return ("provisional" if res["score"] >= 60 else "deprioritize"), ", ".join(reasons)


def run(data):
    w = data.get("weights") or DEFAULT
    check_weights(w)
    scen = dict(SCENARIOS)
    scen["default"] = w
    if data.get("custom_scenario"):
        check_weights(data["custom_scenario"]["weights"])
        scen[data["custom_scenario"].get("name", "custom")] = data["custom_scenario"]["weights"]
    segs = data["segments"]

    sens, leaders = [], {}
    for name, sw in scen.items():
        ranks = sorted(({"segment_id": s["id"], "score": score_segment(s, sw)["score"]} for s in segs),
                       key=lambda r: (r["score"] is None, -(r["score"] or 0)))
        sens.append({"scenario": name, "weights": sw, "ranks": ranks})
        if ranks and ranks[0]["score"] is not None:
            leaders[name] = ranks[0]["segment_id"]
    std = [n for n in SCENARIOS]
    out = []
    for s in segs:
        res = score_segment(s, w)
        conf = overall_confidence({d: s.get("dimensions", {}).get(d, {}) for d in DIMS}, s.get("gates", {}))
        wins = sum(1 for n in std if leaders.get(n) == s["id"])
        v, why = verdict(s, res, conf, wins)
        out.append({"id": s["id"], "label": s.get("label", ""), **{k: res[k] for k in ("score", "lower", "upper", "coverage_pct")},
                    "confidence": conf, "scenario_wins": wins, "verdict": v, "verdict_reason": why})
    out.sort(key=lambda r: (r["score"] is None, -(r["score"] or 0)))

    flags = []
    base = [r["segment_id"] for r in sens[0]["ranks"]]
    for sc in sens[1:]:
        order = [r["segment_id"] for r in sc["ranks"]]
        if order[:1] != base[:1]:
            flags.append(f"rank reversal: leader is {order[0]} under '{sc['scenario']}' vs {base[0]} by default")
    gate_failed = {s["id"] for s in segs if any(v == "fail" for v in s.get("gates", {}).values())}
    scored = [r for r in out if r["score"] is not None and r["id"] not in gate_failed]
    for a, b in zip(scored, scored[1:]):
        if a["score"] - b["score"] < 5:
            flags.append(f"near tie: {a['id']} {a['score']} vs {b['id']} {b['score']} (<5 points) - state tie-break or run a discriminating test")
        if a["lower"] <= b["upper"]:
            flags.append(f"overlapping bounds: {a['id']} [{a['lower']},{a['upper']}] vs {b['id']} [{b['lower']},{b['upper']}]")
    return {"weights": w, "segments": out, "sensitivity": sens, "flags": flags}


def table(r):
    lines = [f"{'Segment':10}{'Score':>8}{'Bounds':>16}{'Cover%':>8}  {'Conf':7}{'Wins':>5}  Verdict"]
    for s in r["segments"]:
        sc = "null" if s["score"] is None else f"{s['score']:.1f}"
        lines.append(f"{s['id']:10}{sc:>8}{('[%.1f, %.1f]' % (s['lower'], s['upper'])):>16}{s['coverage_pct']:>8}  "
                     f"{s['confidence']:7}{s['scenario_wins']:>5}  {s['verdict']} ({s['verdict_reason']})")
    lines.append("")
    for sc in r["sensitivity"]:
        lines.append(f"{sc['scenario']:20} " + "  ".join(f"{x['segment_id']}={'null' if x['score'] is None else round(x['score'], 1)}" for x in sc["ranks"]))
    lines += [""] + (r["flags"] or ["no rank reversals, near ties or overlapping bounds"])
    return "\n".join(lines)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    data = json.load(open(args[0], encoding="utf-8")) if args else json.load(sys.stdin)
    res = run(data)
    print(table(res) if "--table" in sys.argv else json.dumps(res, indent=2))
