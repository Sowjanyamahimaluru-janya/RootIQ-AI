import unittest
import tempfile
from pathlib import Path

from src.reporting.report_generator import generate_report


class TestReportGenerator(unittest.TestCase):

    def test_generate_report(self):
        analysis = {
            "incident_id": "INC-001",
            "total_findings": 1,
            "findings": [
                {
                    "issue": "High CPU Usage",
                    "severity": "CRITICAL",
                    "details": "CPU usage is 95%"
                }
            ]
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "report.txt"

            result = generate_report(analysis, output)

            self.assertTrue(output.exists())
            self.assertEqual(result, str(output))

            content = output.read_text(encoding="utf-8")

            self.assertIn("INC-001", content)
            self.assertIn("High CPU Usage", content)
            self.assertIn("CRITICAL", content)

    def test_invalid_analysis(self):
        with self.assertRaises(ValueError):
            generate_report("invalid")


if __name__ == "__main__":
    unittest.main()