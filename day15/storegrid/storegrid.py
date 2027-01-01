"""STOREGRID: energy storage dispatch stress scorecard for Kuwait grid ops.

Reads an hourly Open-Meteo slice and reports storage stress hours, peak
discharge and solar ramp. Pure functions, no network, no model claim.
"""
import json, os

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "data", "slice.json")

PANEL_AREA_M2 = 1000.0       # assumed PV panel area
PANEL_EFF = 0.18             # panel efficiency
BASE_LOAD_KW = 500.0         # base grid load
MAX_DISCHARGE_KW = 300.0     # max storage discharge
STRESS_TEMP_C = 35.0         # temp above which load rises
STRESS_RH = 80.0             # rh above which losses rise


def load_slice(path=None):
    path = path or DEFAULT_DATA
    with open(path) as f:
        d = json.load(f)
    return d["rows"]


def solar_kw(solar_wm2, area=PANEL_AREA_M2, eff=PANEL_EFF):
    if solar_wm2 is None:
        return 0.0
    return round(solar_wm2 * area * eff / 1000.0, 3)


def load_kw(temp_c, rh_pct, base=BASE_LOAD_KW):
    load = base
    if temp_c is not None and temp_c > STRESS_TEMP_C:
        load += (temp_c - STRESS_TEMP_C) * 15.0
    if rh_pct is not None and rh_pct > STRESS_RH:
        load += (rh_pct - STRESS_RH) * 2.0
    return round(load, 3)


def storage_stress(solar, load, max_discharge=MAX_DISCHARGE_KW):
    net = load - solar
    if net <= 0:
        return 0.0
    if net <= max_discharge:
        return round(net, 3)
    return round(net, 3)


def classify(stress, max_discharge=MAX_DISCHARGE_KW):
    if stress <= 0:
        return "charge"
    if stress <= max_discharge * 0.5:
        return "normal"
    if stress <= max_discharge:
        return "watch"
    return "stress"


def build_report(rows):
    hours = len(rows)
    stress_hours = 0
    peak_stress = 0.0
    peak_load = 0.0
    total_solar = 0.0
    classes = {"charge": 0, "normal": 0, "watch": 0, "stress": 0}
    for r in rows:
        s = solar_kw(r.get("solar_wm2"))
        ld = load_kw(r.get("temp_c"), r.get("rh_pct"))
        st = storage_stress(s, ld)
        c = classify(st)
        classes[c] += 1
        if st > 0:
            stress_hours += 1
        peak_stress = max(peak_stress, st)
        peak_load = max(peak_load, ld)
        total_solar += s
    return {
        "hours": hours,
        "stress_hours": stress_hours,
        "peak_stress_kw": round(peak_stress, 3),
        "peak_load_kw": round(peak_load, 3),
        "avg_solar_kw": round(total_solar / hours, 3) if hours else 0.0,
        "classes": classes,
    }
