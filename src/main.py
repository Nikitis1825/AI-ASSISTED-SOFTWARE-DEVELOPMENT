"""Command-line entry point joining catalog, assessment and reporting."""
import argparse
import json
from pathlib import Path

from .assessment import assess_risks
from .catalog import validate_controls
from .report import build_report


def run(input_path, output_path):
    with open(input_path, encoding="utf-8") as stream:
        payload = json.load(stream)
    system = payload.get("system")
    if not isinstance(system, dict) or not all(isinstance(system.get(k), str) and system[k].strip()
                                                for k in ("system_id", "name")):
        raise ValueError("system.system_id and system.name are required")
    controls_list = payload.get("controls")
    control_ids = validate_controls(controls_list)
    controls = {c["control_id"]: c for c in controls_list}
    scored = assess_risks(payload.get("risks"), control_ids)
    Path(output_path).write_text(build_report(system, controls, scored), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/sample_assessment.json")
    parser.add_argument("--output", default="report.md")
    args = parser.parse_args()
    try:
        run(args.input, args.output)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
