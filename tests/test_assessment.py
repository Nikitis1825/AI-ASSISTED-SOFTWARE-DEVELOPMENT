import unittest

from src.assessment import assess_risks, risk_band
from src.report import build_report

CONTROL_IDS = {"C1"}

def risk(rid, likelihood, impact):
    return {"risk_id": rid, "scenario": "Scenario", "data_category": "records", "control_id": "C1",
            "likelihood": likelihood, "impact": impact, "recommended_action": "Review"}

class AssessmentTests(unittest.TestCase):
    def test_typical_high(self):
        item = assess_risks([risk("R1", 3, 4)], CONTROL_IDS)[0]
        self.assertEqual((item["score"], item["band"]), (12, "High"))

    def test_typical_low(self):
        item = assess_risks([risk("R1", 2, 2)], CONTROL_IDS)[0]
        self.assertEqual((item["score"], item["band"]), (4, "Low"))

    def test_boundary_moderate(self):
        self.assertEqual(risk_band(1 * 5), "Moderate")

    def test_boundary_critical(self):
        self.assertEqual(risk_band(5 * 5), "Critical")

    def test_invalid_likelihood(self):
        with self.assertRaisesRegex(ValueError, "likelihood"):
            assess_risks([risk("R1", 0, 3)], CONTROL_IDS)

    def test_invalid_non_integer_impact(self):
        with self.assertRaisesRegex(ValueError, "impact"):
            assess_risks([risk("R1", 3, 5.5)], CONTROL_IDS)

if __name__ == "__main__":
    unittest.main()
