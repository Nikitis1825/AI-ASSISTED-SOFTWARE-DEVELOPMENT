# Frozen response B (copied from provided transcript; unchanged)
from collections.abc import Mapping
_ID_KEY, _SCORE_KEY, _COST_KEY = "id", "score", "cost"
_MIN_SCORE, _MAX_SCORE = 1, 25

def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)

def _validate_candidates(risks):
    if not isinstance(risks, (list, tuple)):
        raise ValueError("risks must be a list or tuple of mappings")
    seen, candidates = set(), []
    for index, risk in enumerate(risks):
        if not isinstance(risk, Mapping):
            raise ValueError(f"risk at index {index} must be a mapping")
        for key in (_ID_KEY, _SCORE_KEY, _COST_KEY):
            if key not in risk:
                raise ValueError(f"risk at index {index} is missing '{key}'")
        risk_id, score, cost = risk[_ID_KEY], risk[_SCORE_KEY], risk[_COST_KEY]
        if not isinstance(risk_id, str) or not risk_id.strip():
            raise ValueError(f"risk at index {index} has an invalid id")
        if risk_id in seen:
            raise ValueError(f"duplicate risk id: {risk_id!r}")
        if not _is_int(score) or not _MIN_SCORE <= score <= _MAX_SCORE:
            raise ValueError(f"risk {risk_id!r}: score must be an integer 1-25 (booleans rejected)")
        if not _is_int(cost) or cost <= 0:
            raise ValueError(f"risk {risk_id!r}: cost must be an integer greater than zero")
        seen.add(risk_id)
        candidates.append((risk_id, score, cost))
    candidates.sort(key=lambda item: item[0])
    return candidates

def prioritize_actions(risks, budget):
    if not _is_int(budget) or budget < 0:
        raise ValueError("budget must be an integer >= 0 (booleans rejected)")
    items = _validate_candidates(risks)
    n = len(items)
    cap = min(budget, sum(cost for _, _, cost in items))
    f = [[-1] * (cap + 1) for _ in range(n + 1)]
    f[n][0] = 0
    for i in range(n - 1, -1, -1):
        _, score, cost = items[i]
        nxt, cur = f[i + 1], f[i]
        for c in range(cap + 1):
            best = nxt[c]
            if c >= cost and nxt[c - cost] >= 0:
                best = max(best, nxt[c - cost] + score)
            cur[c] = best
    best_score, best_cost = 0, 0
    for c in range(cap + 1):
        if f[0][c] > best_score:
            best_score, best_cost = f[0][c], c
    selected, c = [], best_cost
    for i in range(n):
        risk_id, score, cost = items[i]
        if c >= cost and f[i + 1][c - cost] >= 0 and f[i + 1][c - cost] + score == f[i][c]:
            selected.append(risk_id)
            c -= cost
    return {"selected_ids": selected, "total_cost": best_cost}
