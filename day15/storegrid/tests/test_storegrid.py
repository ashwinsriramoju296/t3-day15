import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import storegrid as sg

SLICE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "slice.json")


def test_load_slice_count():
    rows = sg.load_slice(SLICE)
    assert len(rows) == 24


def test_solar_kw_zero_for_none():
    assert sg.solar_kw(None) == 0.0


def test_solar_kw_positive():
    v = sg.solar_kw(636.0)
    assert v > 0


def test_load_kw_base():
    assert sg.load_kw(20.0, 50.0) == 500.0


def test_load_kw_temp_rise():
    v = sg.load_kw(40.0, 50.0)
    assert v > 500.0


def test_classify_charge():
    assert sg.classify(0.0) == "charge"


def test_classify_stress():
    assert sg.classify(400.0) == "stress"


def test_build_report_keys():
    rows = sg.load_slice(SLICE)
    rep = sg.build_report(rows)
    assert set(rep.keys()) == {"hours", "stress_hours", "peak_stress_kw", "peak_load_kw", "avg_solar_kw", "classes"}


def test_build_report_hours():
    rows = sg.load_slice(SLICE)
    rep = sg.build_report(rows)
    assert rep["hours"] == 24
