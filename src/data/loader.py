import json
from pathlib import Path


def load_json_file(file_path):
    """
    Read incident information from a JSON file.
    """

    file_path = Path(file_path)

    try:
        with file_path.open("r", encoding="utf-8") as file:
            incident_data = json.load(file)

        return incident_data

    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"Incident file not found: {file_path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON format in file: {file_path}"
        ) from error

    except OSError as error:
        raise OSError(
            f"Unable to read file: {file_path}"
        ) from error


def validate_incident_data(data):
    """
    Validate the structure of incoming incident information.
    """

    if not isinstance(data, dict):
        raise ValueError("Incident data must be a dictionary")

    required_fields = [
        "incident_id",
        "service",
        "timestamp",
        "alerts",
        "logs",
        "metrics"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")

    if not isinstance(data["incident_id"], str) or not data["incident_id"].strip():
        raise ValueError("Invalid incident_id")

    if not isinstance(data["service"], str) or not data["service"].strip():
        raise ValueError("Invalid service")

    if not isinstance(data["timestamp"], str) or not data["timestamp"].strip():
        raise ValueError("Invalid timestamp")

    if not isinstance(data["alerts"], list):
        raise ValueError("Alerts must be a list")

    if not isinstance(data["logs"], list):
        raise ValueError("Logs must be a list")

    if not isinstance(data["metrics"], dict):
        raise ValueError("Metrics must be a dictionary")

    return True