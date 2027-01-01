"""SOCTHERM: System on Chip thermal stress scorecard for Bahrain.

Reads an hourly Open-Meteo slice and reports thermal stress hours, humidity
derating and peak junction estimate. Pure functions, no network, no model.
"""
import json, os

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "data", "slice.json")

THERMAL_LIMIT_C = 45.0
HUMIDITY_LIMIT = 85.0
BASE_POWER_W = 5.0
DERATE_PER_C = 0.02
DERATE_PER_RH = 0.01


def load_slice(path=None):
    path = path or DEFAULT_DATA
    with open(path) as f:
        d = json.load(f)
    return d["rows"]


def junction_temp(temp_c, rh_pct, sun_wm2=0.0):
    jt = temp_c if temp_c is not None else 0.0
    if sun_wm2 and sun_wm2 > 400:
        jt += 3.0
    if rh_pct and rh_pct > 70:
        jt += (rh_pct - 70) * 0.1
    return round(jt, 3)


def derating_factor(temp_c, rh_pct):
    f = 1.0
    if temp_c is not None and temp_c > THERMAL_LIMIT_C:
        f -= (temp_c - THERMAL_LIMIT_C) * DERATE_PER_C
    if rh_pct is not None and rh_pct > HUMIDITY_LIMIT:
        f -= (rh_pct - HUMIDITY_LIMIT) * DERATE_PER_RH
    return round(max(0.5, min(1.0, f)), 3)


def thermal_stress(temp_c, rh_pct, sun_wm2=0.0):
    jt = junction_temp(temp_c, rh_pct, sun_wm2)
    if jt < THERMAL_LIMIT_C and (rh_pct or 0) < HUMIDITY_LIMIT:
        return 0.0
    return round(jt - THERMAL_LIMIT_C + max(0, (rh_pct or 0) - HUMIDITY_LIMIT) * 0.2, 3)


def classify(stress):
    if stress <= 0:
        return "ok"
    if stress <= 5:
        return "watch"
    return "stress"


def build_report(rows):
    hours = len(rows)
    stress_hours = 0
    peak_jt = 0.0
    peak_stress = 0.0
    total_derate = 0.0
    classes = {"ok": 0, "watch": 0, "stress": 0}
    for r in rows:
        jt = junction_temp(r.get("temp_c"), r.get("rh_pct"), r.get("solar_wm2"))
        st = thermal_stress(r.get("temp_c"), r.get("rh_pct"), r.get("solar_wm2"))
        c = classify(st)
        classes[c] += 1
        if st > 0:
            stress_hours += 1
        peak_jt = max(peak_jt, jt)
        peak_stress = max(peak_stress, st)
        total_derate += derating_factor(r.get("temp_c"), r.get("rh_pct"))
    return {
        "hours": hours,
        "stress_hours": stress_hours,
        "peak_junction_c": round(peak_jt, 3),
        "peak_stress": round(peak_stress, 3),
        "avg_derating": round(total_derate / hours, 3) if hours else 0.0,
        "classes": classes,
    }
