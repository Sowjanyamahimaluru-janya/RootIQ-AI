# RootIQ-AI
### Intelligent Incident Analysis and Automated Response Recommendation System

RootIQ-AI is a Python-based incident analysis system designed to identify system issues, analyze their severity, generate incident reports, and recommend appropriate corrective actions.

## Features

- JSON-based incident data loading.
- Evidence record handling.
- Automated incident analysis.
- Critical and warning severity identification.
- Automated incident report generation.
- Intelligent response recommendations.
- Unit testing for individual modules.

## Technology Stack

- Python 3
- JSON
- Unittest
- VS Code

## Project Structure

```text
RootIQ-AI/
│
├── reports/
│   └── incident_report.txt
│
├── sample_data/
│   ├── evidence_record.json
│   └── incident.json
│
├── src/
│   ├── analysis/
│   │   ├── __init__.py
│   │   └── incident_analyzer.py
│   │
│   ├── data/
│   │   ├── evidence.py
│   │   └── loader.py
│   │
│   ├── reporting/
│   │   ├── __init__.py
│   │   └── report_generator.py
│   │
│   └── response/
│       ├── __init__.py
│       └── recommendation_engine.py
│
└── tests/
    ├── test_evidence.py
    ├── test_loader.py
    ├── test_report_generator.py
    └── test_recommendation_engine.py
```

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd RootIQ-AI
```

### 3. Run unit tests

```bash
py -m unittest discover -s tests -v
```

### 4. Generate incident analysis

Run the project workflow using the Python modules.

## Sample Incident Analysis

The system can identify issues such as:

- High CPU Usage
- Elevated Memory Usage
- Slow Response Time
- System Errors

It assigns severity levels and recommends corrective actions.

## Testing

All 11 unit tests passed successfully during development.

## Future Enhancements

- Web-based dashboard.
- Real-time incident monitoring.
- AI-powered incident classification.
- PDF report generation.
- Database integration.

## Author

Sowjanya Mahimaluru

B.Tech Computer Science and Engineering