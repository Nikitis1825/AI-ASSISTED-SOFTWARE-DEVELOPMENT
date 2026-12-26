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


def prioritize_actions(risks, budget):
    """Choose risk-remediation actions with maximum score within ``budget``.

    Each candidate is a mapping with a unique, non-empty string ``id``, an
    integer ``score`` from 1 to 25, and a positive integer ``cost``. Boolean
    values are rejected even though ``bool`` subclasses ``int`` in Python.

    Returns a mapping with ``selected_ids`` and ``total_cost``. For equal
    optimal scores, the solution with the lowest cost wins; remaining ties
    prefer the lexicographically earliest IDs. Inputs are not modified.
    This is an exact 0/1 knapsack dynamic program.
    """
    from collections.abc import Mapping

    def is_int(value):
        return isinstance(value, int) and not isinstance(value, bool)

    if not is_int(budget) or budget < 0:
        raise ValueError("budget must be an integer >= 0 (booleans rejected)")
    if not isinstance(risks, (list, tuple)):
        raise ValueError("risks must be a list or tuple of mappings")

    items = []
    seen = set()
    for index, risk in enumerate(risks):
        if not isinstance(risk, Mapping):
            raise ValueError(f"risk at index {index} must be a mapping")
        for key in ("id", "score", "cost"):
            if key not in risk:
                raise ValueError(f"risk at index {index} is missing '{key}'")
        risk_id, score, cost = risk["id"], risk["score"], risk["cost"]
        if not isinstance(risk_id, str) or not risk_id.strip():
            raise ValueError(f"risk at index {index} has an invalid id")
        if risk_id in seen:
            raise ValueError(f"duplicate risk id: {risk_id!r}")
        if not is_int(score) or not 1 <= score <= 25:
            raise ValueError(f"risk {risk_id!r}: score must be an integer 1-25")
        if not is_int(cost) or cost <= 0:
            raise ValueError(f"risk {risk_id!r}: cost must be an integer > 0")
        seen.add(risk_id)
        items.append((risk_id, score, cost))

    items.sort(key=lambda item: item[0])
    n = len(items)
    cap = min(budget, sum(cost for _, _, cost in items))
    # Suffix DP: best score obtainable using items[i:] at exact total cost c.
    dp = [[-1] * (cap + 1) for _ in range(n + 1)]
    dp[n][0] = 0
    for i in range(n - 1, -1, -1):
        _, score, cost = items[i]
        for c in range(cap + 1):
            best = dp[i + 1][c]
            if c >= cost and dp[i + 1][c - cost] >= 0:
                best = max(best, dp[i + 1][c - cost] + score)
            dp[i][c] = best

    best_score, best_cost = 0, 0
    for cost, score in enumerate(dp[0]):
        if score > best_score:
            best_score, best_cost = score, cost

    selected = []
    remaining_cost = best_cost
    for i, (risk_id, score, cost) in enumerate(items):
        if (remaining_cost >= cost and dp[i + 1][remaining_cost - cost] >= 0
                and dp[i + 1][remaining_cost - cost] + score == dp[i][remaining_cost]):
            selected.append(risk_id)
            remaining_cost -= cost
    return {"selected_ids": selected, "total_cost": best_cost}


def prioritization_markdown(result):
    """Render the structured prioritization result as a Markdown section."""
    lines = ["## Budget-based action prioritization", "",
             "| Action ID | Cost |", "|---|---:|"]
    lines.extend("| {} | {} |".format(str(rid).replace("|", "\\|"), "") for rid in result["selected_ids"])
    if not result["selected_ids"]:
        lines.append("| — | — |")
    lines.extend(["", "Total cost: {}  ".format(result["total_cost"]),
                  "Total value: {}  ".format(result["total_value"]),
                  "Remaining budget: {}".format(result["remaining_budget"]), ""])
    return "\n".join(lines)


def prioritize_actions_report(risks, budget):
    """Reporter adapter; standalone until a budget input is added to src.main."""
    result = prioritize_actions(risks, budget)
    by_id = {risk["id"]: risk for risk in risks}
    value = sum(by_id[rid]["score"] for rid in result["selected_ids"])
    return {"selected_ids": result["selected_ids"], "total_cost": result["total_cost"],
            "total_value": value, "remaining_budget": budget - result["total_cost"]}
