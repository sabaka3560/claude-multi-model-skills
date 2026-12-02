"""Golden tests for the PASS scorer. Expected numbers are hand-calculated from the formula
PASS = 10 * sum(weight_d * score_d) and the interval rules in references/scoring.md."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "pass-icp-research"
spec = importlib.util.spec_from_file_location("pass_score", SKILL / "scripts" / "pass_score.py")
ps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ps)

PASS_GATES = {"product_fit": "pass", "buyer": "pass", "constraints": "pass", "economics": "pass"}


def seg(id_, p, a, s, sp, conf=("high", "high", "medium", "medium"), gates=None, **kw):
    dims = {}
    for name, val, c in zip(ps.DIMS, (p, a, s, sp), conf):
        dims[name] = {"score": val, "confidence": c if val is not None else "unknown"}
    return {"id": id_, "dimensions": dims, "gates": gates or dict(PASS_GATES), **kw}


def by_id(res):
    return {s["id"]: s for s in res["segments"]}


def test_worked_example_matches_skill_text():
    # SKILL worked example: A = 10*(0.35*8+0.25*7+0.25*8+0.15*5) = 73; B = 54.5
    res = ps.run({"segments": [seg("A", 8, 7, 8, 5),
                               seg("B", 9, 3, 2, 7, conf=("medium", "low", "medium", "low"),
                                   gates={**PASS_GATES, "constraints": "unknown"})]})
    s = by_id(res)
    assert s["A"]["score"] == 73.0
    assert (s["A"]["lower"], s["A"]["upper"]) == (59.0, 87.0)  # +-1 high, +-2 medium
    assert s["A"]["verdict"] == "recommend_for_validation"
    assert s["B"]["score"] == 54.5
    assert s["B"]["verdict"] == "provisional"


def test_scenarios_hand_calculated():
    res = ps.run({"segments": [seg("A", 8, 7, 8, 5)]})
    got = {sc["scenario"]: sc["ranks"][0]["score"] for sc in res["sensitivity"]}
    assert got == {"default": 73.0, "equal": 70.0, "urgency_first": 75.0, "distribution_first": 72.0}


def test_unknown_dimension_gives_null_score_and_full_range():
    res = ps.run({"segments": [seg("C", 8, 7, 8, None)]})
    c = by_id(res)["C"]
    assert c["score"] is None
    assert (c["lower"], c["upper"]) == (54.5, 91.5)  # spread contributes 0..10
    assert c["coverage_pct"] == 85.0
    assert c["verdict"] == "provisional"


def test_all_unknown_is_insufficient_evidence():
    res = ps.run({"segments": [seg("Z", None, None, None, None)]})
    z = by_id(res)["Z"]
    assert z["score"] is None and z["coverage_pct"] == 0.0
    assert z["verdict"] == "insufficient_evidence"


def test_failed_gate_deprioritises_even_high_scores():
    res = ps.run({"segments": [seg("G", 10, 10, 10, 10, conf=("high",) * 4,
                                   gates={**PASS_GATES, "product_fit": "fail"})]})
    assert by_id(res)["G"]["verdict"] == "deprioritize"


def test_low_access_blocks_recommendation():
    res = ps.run({"segments": [seg("L", 10, 5, 10, 10, conf=("high",) * 4)]})
    l = by_id(res)["L"]
    assert l["score"] == 87.5  # 10*(3.5+1.25+2.5+1.5)
    assert l["verdict"] != "recommend_for_validation"
    assert "access<6" in l["verdict_reason"]


def test_near_tie_and_overlap_flags():
    res = ps.run({"segments": [seg("A", 8, 7, 8, 5), seg("B", 8, 7, 7, 5)]})
    assert any(f.startswith("near tie") for f in res["flags"])
    assert any(f.startswith("overlapping bounds") for f in res["flags"])


def test_failed_gate_segments_excluded_from_tie_flags():
    res = ps.run({"segments": [seg("A", 8, 7, 8, 5),
                               seg("F", 8, 7, 8, 5, gates={**PASS_GATES, "buyer": "fail"})]})
    assert not any("F" in f for f in res["flags"])


def test_custom_weights_override_and_validation():
    res = ps.run({"weights": {"pain": 0.25, "access": 0.25, "speed": 0.25, "spread": 0.25},
                  "segments": [seg("A", 8, 7, 8, 5)]})
    assert by_id(res)["A"]["score"] == 70.0
    with pytest.raises(SystemExit):
        ps.run({"weights": {"pain": 0.5, "access": 0.5, "speed": 0.5, "spread": 0.5},
                "segments": [seg("A", 8, 7, 8, 5)]})


def test_conflict_width_widens_bounds():
    s = seg("W", 8, 7, 8, 5)
    s["dimensions"]["pain"]["width"] = 4
    w = by_id(ps.run({"segments": [s]}))["W"]
    assert w["lower"] == pytest.approx(48.5)  # pain 8-4, access 7-1, speed 8-2, spread 5-2


def test_golden_illustrative_example_is_stable():
    data = json.loads((SKILL / "examples" / "illustrative-scores.json").read_text(encoding="utf-8"))
    s = by_id(ps.run(data))
    assert [s[k]["score"] for k in ("S1", "S2", "S5", "S3")] == [67.0, 62.5, 62.0, 60.5]
    assert s["S4"]["score"] is None
    assert s["S1"]["scenario_wins"] == 4
    assert s["S3"]["verdict"] == "deprioritize" and s["S1"]["verdict"] == "provisional"
