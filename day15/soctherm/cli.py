"""SOCTHERM CLI."""
import argparse, json, os, sys

HERE = os.path.dirname(__file__)
sys.path.insert(0, HERE)
import soctherm as st


def main(argv=None):
    p = argparse.ArgumentParser(description="SOCTHERM SoC thermal stress scorecard")
    p.add_argument("--data", default=os.path.join(HERE, "data", "slice.json"))
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    rows = st.load_slice(args.data)
    rep = st.build_report(rows)
    if args.json:
        print(json.dumps(rep, indent=2))
        return
    print("SOCTHERM SoC thermal stress scorecard")
    print("hours:", rep["hours"])
    print("stress hours:", rep["stress_hours"])
    print("peak junction C:", rep["peak_junction_c"])
    print("peak stress:", rep["peak_stress"])
    print("avg derating:", rep["avg_derating"])
    print("classes:", rep["classes"])


if __name__ == "__main__":
    main()
