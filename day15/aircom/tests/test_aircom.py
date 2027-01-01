import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import aircom as ac

SLICE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "slice.json")


def test_load_slice_count():
    rows = ac.load_slice(SLICE)
    assert len(rows) == 24


def test_visibility_ok_true():
    assert ac.visibility_ok(10000.0) is True


def test_visibility_ok_false():
    assert ac.visibility_ok(1000.0) is False


def test_wind_stress_zero():
    assert ac.wind_stress(20.0) == 0.0


def test_wind_stress_positive():
    assert ac.wind_stress(40.0) > 0


def test_classify_ready():
    assert ac.classify(90.0) == "ready"


def test_classify_not_ready():
    assert ac.classify(30.0) == "not_ready"


def test_comm_readiness_range():
    s = ac.comm_readiness(10000.0, 10.0, 50.0)
    assert 0 <= s <= 100


def test_build_report_keys():
    rows = ac.load_slice(SLICE)
    rep = ac.build_report(rows)
    assert set(rep.keys()) == {"hours", "low_vis_hours", "high_wind_hours", "ready_hours", "peak_wind_kph", "min_visibility_m", "avg_readiness", "classes"}


def test_build_report_hours():
    rows = ac.load_slice(SLICE)
    rep = ac.build_report(rows)
    assert rep["hours"] == 24
