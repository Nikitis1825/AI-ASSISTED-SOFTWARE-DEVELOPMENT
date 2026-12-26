import copy

import pytest

from src.assessment import prioritize_actions, prioritize_actions_report, prioritization_markdown


def test_ac01_optimal_beats_greedy():
    items = [{"id": "a", "score": 10, "cost": 6}, {"id": "b", "score": 9, "cost": 5},
             {"id": "c", "score": 9, "cost": 5}]
    assert prioritize_actions(items, 10) == {"selected_ids": ["b", "c"], "total_cost": 10}


def test_ac02_empty_and_zero_budget():
    assert prioritize_actions([], 0) == {"selected_ids": [], "total_cost": 0}
    assert prioritize_actions([{"id": "a", "score": 2, "cost": 1}], 0)["selected_ids"] == []


def test_ac03_ties_and_input_order_reproducibility():
    items = [{"id": "z", "score": 5, "cost": 2}, {"id": "a", "score": 5, "cost": 2}]
    assert prioritize_actions(items, 2)["selected_ids"] == ["a"]
    assert prioritize_actions(list(reversed(items)), 2)["selected_ids"] == ["a"]


def test_ac04_rejects_blank_duplicate_and_bad_ids():
    with pytest.raises(ValueError): prioritize_actions([{"id": " ", "score": 1, "cost": 1}], 1)
    with pytest.raises(ValueError): prioritize_actions([{"id": "x", "score": 1, "cost": 1}] * 2, 2)


def test_ac05_rejects_bool_and_negative_values():
    for items, budget in [([], True), ([{"id": "x", "score": True, "cost": 1}], 1),
                          ([{"id": "x", "score": 1, "cost": -1}], 1), ([], -1)]:
        with pytest.raises(ValueError): prioritize_actions(items, budget)


def test_ac06_does_not_mutate_inputs():
    items = [{"id": "x", "score": 2, "cost": 1}]
    before = copy.deepcopy(items)
    prioritize_actions(items, 2)
    assert items == before


def test_ac07_large_budget_is_capped():
    assert prioritize_actions([{"id": "x", "score": 2, "cost": 1}], 10 ** 100)["total_cost"] == 1


def test_ac08_stable_sorted_ids_on_ties():
    items = [{"id": "b", "score": 3, "cost": 1}, {"id": "a", "score": 3, "cost": 1}]
    assert prioritize_actions(items, 1)["selected_ids"] == ["a"]


def test_reporter_adapter_and_markdown():
    result = prioritize_actions_report([{"id": "x", "score": 4, "cost": 2}], 5)
    assert result == {"selected_ids": ["x"], "total_cost": 2, "total_value": 4, "remaining_budget": 3}
    md = prioritization_markdown(result)
    assert "## Budget-based action prioritization" in md and "Total value: 4" in md
