import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from agents.reasoner import ReasonerAgent


class TestReasoner(unittest.TestCase):
    def setUp(self):
        self.reasoner = ReasonerAgent()

    def test_pathogenic_variant(self):
        variant = {
            "id": "BRCA1:c.5266dupC",
            "consequence": "frameshift_variant",
            "external_data": {
                "gnomAD_AF": 0.0,
                "clinvar": {
                    "submissions": [
                        {"classification": "Pathogenic"},
                        {"classification": "Pathogenic"},
                    ]
                },
                "revel": 0.96,
            },
        }
        result = self.reasoner.evaluate(variant)
        self.assertIn(result["classification"], ["Pathogenic", "Likely Pathogenic"])
        self.assertGreater(result["confidence"], 0.9)
        self.assertGreaterEqual(result["total_score"], 4)

    def test_benign_variant(self):
        variant = {
            "id": "Test:Benign",
            "consequence": "missense_variant",
            "external_data": {
                "gnomAD_AF": 0.08,
                "clinvar": {"submissions": []},
                "revel": 0.05,
            },
        }
        result = self.reasoner.evaluate(variant)
        self.assertIn(result["classification"], ["Benign", "Likely Benign"])
        self.assertLess(result["total_score"], 0)

    def test_uncertain_variant(self):
        variant = {
            "id": "Test:Uncertain",
            "consequence": "missense_variant",
            "external_data": {
                "gnomAD_AF": 0.001,
                "clinvar": {"submissions": []},
                "revel": 0.5,
            },
        }
        result = self.reasoner.evaluate(variant)
        self.assertEqual(result["classification"], "Uncertain Significance")


if __name__ == "__main__":
    unittest.main()
