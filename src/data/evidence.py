import hashlib
import json
from pathlib import Path


def calculate_file_hash(file_path):
    """Calculate SHA256 hash of an evidence file."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Evidence file not found: {file_path}")

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_evidence_record(file_path):
    """Create an evidence record with file details and hash."""

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Evidence file not found: {file_path}")

    return {
        "file_name": file_path.name,
        "file_path": str(file_path),
        "file_size": file_path.stat().st_size,
        "sha256": calculate_file_hash(file_path)
    }


def save_evidence_record(record, output_path):
    """Save evidence record as JSON."""

    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(record, file, indent=4)

    return True