import copy
import unittest

from src.assessment import prioritize_actions

class PrioritizeActionsTests(unittest.TestCase):
    def test_exact_knapsack_beats_single_high_cost_action(self):
        risks = [
            {"id": "a", "score": 10, "cost": 6},
            {"id": "b", "score": 9, "cost": 5},
            {"id": "c", "score": 9, "cost": 5},
        ]
        self.assertEqual(prioritize_actions(risks, 10), {"selected_ids": ["b", "c"], "total_cost": 10})

    def test_empty_and_zero_budget(self):
        self.assertEqual(prioritize_actions([], 7), {"selected_ids": [], "total_cost": 0})
        self.assertEqual(prioritize_actions([{"id": "a", "score": 5, "cost": 1}], 0),
                         {"selected_ids": [], "total_cost": 0})

    def test_score_tie_uses_lower_cost(self):
        risks = [{"id": "a", "score": 8, "cost": 5}, {"id": "b", "score": 8, "cost": 4}]
        self.assertEqual(prioritize_actions(risks, 5), {"selected_ids": ["b"], "total_cost": 4})

    def test_remaining_tie_prefers_lexically_earlier_id(self):
        risks = [{"id": "z", "score": 5, "cost": 2}, {"id": "a", "score": 5, "cost": 2}]
        self.assertEqual(prioritize_actions(risks, 2), {"selected_ids": ["a"], "total_cost": 2})

    def test_input_is_not_mutated(self):
        risks = [{"id": "a", "score": 7, "cost": 2}, {"id": "b", "score": 5, "cost": 2}]
        before = copy.deepcopy(risks)
        prioritize_actions(risks, 4)
        self.assertEqual(risks, before)

    def test_rejects_boolean_values(self):
        with self.assertRaises(ValueError):
            prioritize_actions([{"id": "a", "score": True, "cost": 1}], 1)
        with self.assertRaises(ValueError):
            prioritize_actions([], True)

    def test_rejects_duplicate_or_blank_ids_and_unknown_fields(self):
        with self.assertRaises(ValueError):
            prioritize_actions([{"id": "x", "score": 2, "cost": 1},
                                {"id": "x", "score": 3, "cost": 1}], 2)
        with self.assertRaises(ValueError):
            prioritize_actions([{"id": " ", "score": 2, "cost": 1}], 2)
        with self.assertRaises(ValueError):
            prioritize_actions([{"id": "x", "score": 2}], 2)

    def test_large_budget_is_capped(self):
        self.assertEqual(prioritize_actions([{"id": "a", "score": 25, "cost": 1}], 10**9),
                         {"selected_ids": ["a"], "total_cost": 1})

if __name__ == "__main__":
    unittest.main()
