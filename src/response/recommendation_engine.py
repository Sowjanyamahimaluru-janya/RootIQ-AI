def generate_recommendations(analysis):

    if not isinstance(analysis, dict):
        raise ValueError("Analysis must be a dictionary")

    findings = analysis.get("findings", [])

    if not isinstance(findings, list):
        raise ValueError("Findings must be a list")

    recommendations = []

    for finding in findings:

        issue = finding.get("issue", "").lower()
        severity = finding.get("severity", "").upper()

        if "cpu" in issue:
            action = "Check running processes and reduce unnecessary CPU usage."

        elif "memory" in issue:
            action = "Identify memory-intensive applications and optimize memory usage."

        elif "response time" in issue:
            action = "Check server performance and optimize slow database queries."

        elif "system error" in issue:
            action = "Investigate system logs and check database connectivity."

        else:
            action = "Investigate the incident and monitor system performance."

        if severity == "CRITICAL":
            priority = "IMMEDIATE"
        elif severity == "WARNING":
            priority = "HIGH"
        else:
            priority = "NORMAL"

        recommendations.append({
            "issue": finding.get("issue", "Unknown"),
            "severity": severity,
            "priority": priority,
            "recommended_action": action
        })

    return recommendations