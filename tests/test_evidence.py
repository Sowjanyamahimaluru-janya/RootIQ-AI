import unittest
import tempfile
import json
from pathlib import Path

from src.data.evidence import (
    calculate_file_hash,
    create_evidence_record,
    save_evidence_record
)


class TestEvidence(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_dir.name) / "test.txt"
        self.test_file.write_text("RootIQ-AI evidence test", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_calculate_file_hash(self):
        result = calculate_file_hash(self.test_file)
        self.assertEqual(len(result), 64)

    def test_create_evidence_record(self):
        record = create_evidence_record(self.test_file)

        self.assertEqual(record["file_name"], "test.txt")
        self.assertEqual(record["file_size"], 23)
        self.assertIn("sha256", record)

    def test_save_evidence_record(self):
        record = create_evidence_record(self.test_file)
        output_file = Path(self.temp_dir.name) / "record.json"

        result = save_evidence_record(record, output_file)

        self.assertTrue(result)
        self.assertTrue(output_file.exists())

        with output_file.open("r", encoding="utf-8") as file:
            saved_data = json.load(file)

        self.assertEqual(saved_data["file_name"], "test.txt")


if __name__ == "__main__":
    unittest.main()