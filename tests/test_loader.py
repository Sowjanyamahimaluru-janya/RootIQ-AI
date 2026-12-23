import unittest
import tempfile
import json
from pathlib import Path

from src.data.loader import load_json_file, validate_incident_data


class TestLoader(unittest.TestCase):

    def setUp(self):
        self.valid_data = {
            "incident_id": "INC-001",
            "service": "Payment Service",
            "timestamp": "2026-12-23T10:30:00",
            "alerts": [{"type": "HIGH_CPU", "value": 95}],
            "logs": [{"level": "ERROR", "message": "Database timeout"}],
            "metrics": {
                "cpu_usage": 95,
                "memory_usage": 80,
                "response_time": 5000
            }
        }

    def test_valid_incident_data(self):
        self.assertTrue(validate_incident_data(self.valid_data))

    def test_missing_required_field(self):
        invalid_data = {}
        with self.assertRaises(ValueError):
            validate_incident_data(invalid_data)

    def test_invalid_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "invalid.json"
            file_path.write_text("{invalid json", encoding="utf-8")

            with self.assertRaises(ValueError):
                load_json_file(file_path)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_json_file("missing_file.json")


if __name__ == "__main__":
    unittest.main()