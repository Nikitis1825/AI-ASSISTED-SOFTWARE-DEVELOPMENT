"""Risk input validation, scoring and deterministic prioritization."""

BANDS = ((4, "Low"), (9, "Moderate"), (16, "High"), (25, "Critical"))


def risk_band(score):
    for upper, label in BANDS:
        if score <= upper:
            return label
    raise ValueError("score must be between 1 and 25")


def _rating(risk, field):
    value = risk.get(field)
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
        raise ValueError(f"{risk.get('risk_id', 'risk')}.{field} must be an integer from 1 to 5")
    return value


def assess_risks(risks, control_ids):
    if not isinstance(risks, list):
        raise ValueError("risks must be a list")
    scored = []
    seen = set()
    for index, risk in enumerate(risks):
        if not isinstance(risk, dict):
            raise ValueError(f"risks[{index}] must be an object")
        rid = risk.get("risk_id")
        if not isinstance(rid, str) or not rid.strip():
            raise ValueError(f"risks[{index}].risk_id is required")
        if rid in seen:
            raise ValueError(f"duplicate risk_id: {rid}")
        seen.add(rid)
        for field in ("scenario", "data_category", "control_id", "recommended_action"):
            if not isinstance(risk.get(field), str) or not risk[field].strip():
                raise ValueError(f"{rid}.{field} is required")
        if risk["control_id"] not in control_ids:
            raise ValueError(f"{rid}.control_id references unknown control {risk['control_id']}")
        likelihood, impact = _rating(risk, "likelihood"), _rating(risk, "impact")
        score = likelihood * impact
        scored.append({**risk, "score": score, "band": risk_band(score)})
    return sorted(scored, key=lambda r: (-r["score"], -r["impact"], r["risk_id"]))
