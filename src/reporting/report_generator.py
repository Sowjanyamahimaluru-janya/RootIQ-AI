from pathlib import Path


def generate_report(analysis, output_path="reports/incident_report.txt"):
    """
    Generate a readable incident analysis report.
    """

    if not isinstance(analysis, dict):
        raise ValueError("Analysis must be a dictionary")

    incident_id = analysis.get("incident_id", "UNKNOWN")
    total_findings = analysis.get("total_findings", 0)
    findings = analysis.get("findings", [])

    if not isinstance(findings, list):
        raise ValueError("Findings must be a list")

    report = []

    report.append("=" * 50)
    report.append("          ROOTIQ-AI INCIDENT ANALYSIS REPORT")
    report.append("=" * 50)

    report.append(f"\nIncident ID: {incident_id}")
    report.append(f"Total Findings: {total_findings}")

    report.append("\n" + "-" * 50)
    report.append("INCIDENT FINDINGS")
    report.append("-" * 50)

    for index, finding in enumerate(findings, start=1):
        report.append(f"\nFinding {index}")
        report.append(f"Issue: {finding.get('issue', 'Unknown')}")
        report.append(f"Severity: {finding.get('severity', 'Unknown')}")
        report.append(f"Details: {finding.get('details', 'No details')}")

    report.append("\n" + "=" * 50)
    report.append("             END OF REPORT")
    report.append("=" * 50)

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(report))

    return str(output_path)