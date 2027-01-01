"""STOREGRID CLI."""
import argparse, json, os, sys

HERE = os.path.dirname(__file__)
sys.path.insert(0, HERE)
import storegrid as sg


def main(argv=None):
    p = argparse.ArgumentParser(description="STOREGRID storage stress scorecard")
    p.add_argument("--data", default=os.path.join(HERE, "data", "slice.json"))
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    rows = sg.load_slice(args.data)
    rep = sg.build_report(rows)
    if args.json:
        print(json.dumps(rep, indent=2))
        return
    print("STOREGRID energy storage stress scorecard")
    print("hours:", rep["hours"])
    print("stress hours:", rep["stress_hours"])
    print("peak stress kW:", rep["peak_stress_kw"])
    print("peak load kW:", rep["peak_load_kw"])
    print("avg solar kW:", rep["avg_solar_kw"])
    print("classes:", rep["classes"])


if __name__ == "__main__":
    main()
