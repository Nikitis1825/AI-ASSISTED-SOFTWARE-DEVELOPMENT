# Frozen response A (copied from provided transcript; unchanged)

def prioritize_actions(risks, budget):
    if isinstance(budget, bool) or not isinstance(budget, int):
        raise TypeError("budget must be an integer")
    if budget < 0:
        raise ValueError("budget must be non-negative")
    if isinstance(risks, (str, bytes)) or not hasattr(risks, "__iter__") or isinstance(risks, dict):
        raise TypeError("risks must be a sequence of risk records")
    items = []
    seen = set()
    for r in risks:
        try:
            rid, score, cost = r["id"], r["score"], r["cost"]
        except (KeyError, TypeError):
            raise ValueError("each risk must be a mapping with 'id', 'score', 'cost'")
        try:
            if rid in seen:
                raise ValueError(f"duplicate risk id: {rid!r}")
            seen.add(rid)
        except TypeError:
            raise TypeError("risk id must be hashable")
        for name, val in (("score", score), ("cost", cost)):
            if isinstance(val, bool) or not isinstance(val, int):
                raise TypeError(f"risk {rid!r}: {name} must be an integer")
        if not 1 <= score <= 25:
            raise ValueError(f"risk {rid!r}: score must be between 1 and 25")
        if cost <= 0:
            raise ValueError(f"risk {rid!r}: cost must be greater than zero")
        items.append((rid, score, cost))
    items = [it for it in items if it[2] <= budget]
    if not items:
        return [], 0
    max_score = 25 * len(items)
    INF = float("inf")
    min_cost = [INF] * (max_score + 1)
    min_cost[0] = 0
    taken = []
    reach = 0
    for _, score, cost in items:
        mask = 0
        for s in range(reach, -1, -1):
            c = min_cost[s]
            if c != INF and c + cost < min_cost[s + score] and c + cost <= budget:
                min_cost[s + score] = c + cost
                mask |= 1 << (s + score)
        reach += score
        taken.append(mask)
    best = max(s for s in range(max_score + 1) if min_cost[s] <= budget)
    chosen = []
    s = best
    for i in range(len(items) - 1, -1, -1):
        if (taken[i] >> s) & 1:
            chosen.append(i)
            s -= items[i][1]
    chosen.sort()
    ids = [items[i][0] for i in chosen]
    total_cost = sum(items[i][2] for i in chosen)
    return ids, total_cost
