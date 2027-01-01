"""AIRCOM CLI."""
import argparse, json, os, sys

HERE = os.path.dirname(__file__)
sys.path.insert(0, HERE)
import aircom as ac


def main(argv=None):
    p = argparse.ArgumentParser(description="AIRCOM aviation comm readiness")
    p.add_argument("--data", default=os.path.join(HERE, "data", "slice.json"))
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    rows = ac.load_slice(args.data)
    rep = ac.build_report(rows)
    if args.json:
        print(json.dumps(rep, indent=2))
        return
    print("AIRCOM aviation communication readiness")
    print("hours:", rep["hours"])
    print("low vis hours:", rep["low_vis_hours"])
    print("high wind hours:", rep["high_wind_hours"])
    print("ready hours:", rep["ready_hours"])
    print("peak wind kph:", rep["peak_wind_kph"])
    print("min visibility m:", rep["min_visibility_m"])
    print("avg readiness:", rep["avg_readiness"])
    print("classes:", rep["classes"])


if __name__ == "__main__":
    main()
