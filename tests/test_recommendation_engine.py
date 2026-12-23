import unittest

from src.response.recommendation_engine import generate_recommendations


class TestRecommendationEngine(unittest.TestCase):

    def test_generate_recommendations(self):
        analysis = {
            "incident_id": "INC-001",
            "findings": [
                {
                    "issue": "High CPU Usage",
                    "severity": "CRITICAL",
                    "details": "CPU usage is 95%"
                },
                {
                    "issue": "Elevated Memory Usage",
                    "severity": "WARNING",
                    "details": "Memory usage is 80%"
                }
            ]
        }

        result = generate_recommendations(analysis)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["priority"], "IMMEDIATE")
        self.assertEqual(result[1]["priority"], "HIGH")

    def test_invalid_analysis(self):
        with self.assertRaises(ValueError):
            generate_recommendations("invalid")


if __name__ == "__main__":
    unittest.main()