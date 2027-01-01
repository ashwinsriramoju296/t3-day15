"""AIRCOM: aviation communication readiness scorecard for Monaco.

Reads an hourly Open-Meteo slice and reports low-visibility hours, wind
stress and communication readiness. Pure functions, no network, no model.
"""
import json, os

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "data", "slice.json")

VIS_LIMIT_M = 5000.0
WIND_LIMIT_KPH = 30.0
RH_LIMIT = 85.0


def load_slice(path=None):
    path = path or DEFAULT_DATA
    with open(path) as f:
        d = json.load(f)
    return d["rows"]


def visibility_ok(vis_m, limit=VIS_LIMIT_M):
    if vis_m is None:
        return False
    return vis_m >= limit


def wind_stress(wind_kph, limit=WIND_LIMIT_KPH):
    if wind_kph is None:
        return 0.0
    if wind_kph <= limit:
        return 0.0
    return round(wind_kph - limit, 3)


def comm_readiness(vis_m, wind_kph, rh_pct):
    score = 100.0
    if not visibility_ok(vis_m):
        score -= 40.0
    ws = wind_stress(wind_kph)
    score -= min(30.0, ws)
    if rh_pct is not None and rh_pct > RH_LIMIT:
        score -= (rh_pct - RH_LIMIT) * 0.5
    return round(max(0.0, score), 3)


def classify(score):
    if score >= 80:
        return "ready"
    if score >= 50:
        return "degraded"
    return "not_ready"


def build_report(rows):
    hours = len(rows)
    low_vis_hours = 0
    high_wind_hours = 0
    ready_hours = 0
    peak_wind = 0.0
    min_vis = None
    total_score = 0.0
    classes = {"ready": 0, "degraded": 0, "not_ready": 0}
    for r in rows:
        vis = r.get("visibility_m")
        wind = r.get("wind_kph")
        rh = r.get("rh_pct")
        if not visibility_ok(vis):
            low_vis_hours += 1
        if wind is not None and wind > WIND_LIMIT_KPH:
            high_wind_hours += 1
        score = comm_readiness(vis, wind, rh)
        c = classify(score)
        classes[c] += 1
        if c == "ready":
            ready_hours += 1
        peak_wind = max(peak_wind, wind or 0.0)
        if min_vis is None or (vis is not None and vis < min_vis):
            min_vis = vis
        total_score += score
    return {
        "hours": hours,
        "low_vis_hours": low_vis_hours,
        "high_wind_hours": high_wind_hours,
        "ready_hours": ready_hours,
        "peak_wind_kph": round(peak_wind, 3),
        "min_visibility_m": min_vis if min_vis is not None else 0.0,
        "avg_readiness": round(total_score / hours, 3) if hours else 0.0,
        "classes": classes,
    }
