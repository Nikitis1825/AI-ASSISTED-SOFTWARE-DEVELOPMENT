"""Report generation; consumes scored records without recalculating them."""

BANDS = ("Low", "Moderate", "High", "Critical")


def build_report(system, controls, scored_risks):
    counts = {band: sum(r["band"] == band for r in scored_risks) for band in BANDS}
    lines = [f"# Risk assessment: {system['name']}", "", f"System ID: {system['system_id']}", "",
             "## Summary", "", "| Band | Count |", "|---|---:|"]
    lines.extend(f"| {band} | {counts[band]} |" for band in BANDS)
    lines += ["", "## Prioritized risks", "", "| Risk | Scenario | Score | Band | Control | Recommended action |",
              "|---|---|---:|---|---|---|"]
    for risk in scored_risks:
        control = controls[risk["control_id"]]
        cells = [risk["risk_id"], risk["scenario"], str(risk["score"]), risk["band"],
                 f"{risk['control_id']}: {control['title']}", risk["recommended_action"]]
        lines.append("| " + " | ".join(s.replace("|", "\\|").replace("\n", " ") for s in cells) + " |")
    if not scored_risks:
        lines.append("| — | No risks recorded | 0 | — | — | — |")
    lines += ["", "*Decision-support output only; ratings and control applicability require human review.*", ""]
    return "\n".join(lines)
