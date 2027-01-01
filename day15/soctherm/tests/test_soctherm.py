import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import soctherm as st

SLICE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "slice.json")


def test_load_slice_count():
    rows = st.load_slice(SLICE)
    assert len(rows) == 24


def test_junction_temp_none():
    assert st.junction_temp(None, 50.0) == 0.0


def test_derating_factor_ok():
    f = st.derating_factor(30.0, 60.0)
    assert f == 1.0


def test_derating_factor_clamped():
    f = st.derating_factor(60.0, 95.0)
    assert f <= 1.0 and f >= 0.5


def test_classify_ok():
    assert st.classify(0.0) == "ok"


def test_classify_stress():
    assert st.classify(10.0) == "stress"


def test_thermal_stress_zero():
    assert st.thermal_stress(25.0, 50.0) == 0.0


def test_build_report_keys():
    rows = st.load_slice(SLICE)
    rep = st.build_report(rows)
    assert set(rep.keys()) == {"hours", "stress_hours", "peak_junction_c", "peak_stress", "avg_derating", "classes"}


def test_build_report_hours():
    rows = st.load_slice(SLICE)
    rep = st.build_report(rows)
    assert rep["hours"] == 24
