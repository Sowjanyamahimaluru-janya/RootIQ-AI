def analyze_incident(data):
    """
    Analyze incident data and identify system issues.
    """

    if not isinstance(data, dict):
        raise ValueError("Incident data must be a dictionary")

    findings = []

    metrics = data.get("metrics", {})
    alerts = data.get("alerts", [])
    logs = data.get("logs", [])

    # Analyze CPU usage
    cpu = metrics.get("cpu_usage", 0)

    if cpu >= 90:
        findings.append({
            "issue": "High CPU Usage",
            "severity": "CRITICAL",
            "details": f"CPU usage is {cpu}%"
        })

    elif cpu >= 75:
        findings.append({
            "issue": "Elevated CPU Usage",
            "severity": "WARNING",
            "details": f"CPU usage is {cpu}%"
        })

    # Analyze Memory usage
    memory = metrics.get("memory_usage", 0)

    if memory >= 90:
        findings.append({
            "issue": "High Memory Usage",
            "severity": "CRITICAL",
            "details": f"Memory usage is {memory}%"
        })

    elif memory >= 75:
        findings.append({
            "issue": "Elevated Memory Usage",
            "severity": "WARNING",
            "details": f"Memory usage is {memory}%"
        })

    # Analyze Response time
    response_time = metrics.get("response_time", 0)

    if response_time >= 5000:
        findings.append({
            "issue": "Slow Response Time",
            "severity": "CRITICAL",
            "details": f"Response time is {response_time} ms"
        })

    elif response_time >= 2000:
        findings.append({
            "issue": "Elevated Response Time",
            "severity": "WARNING",
            "details": f"Response time is {response_time} ms"
        })

    # Analyze alerts
    for alert in alerts:
        findings.append({
            "issue": alert.get("type", "Unknown Alert"),
            "severity": "WARNING",
            "details": f"Alert value: {alert.get('value', 'N/A')}"
        })

    # Analyze error logs
    for log in logs:
        if log.get("level", "").upper() in ["ERROR", "CRITICAL"]:
            findings.append({
                "issue": "System Error",
                "severity": "CRITICAL",
                "details": log.get("message", "No error details")
            })

    return {
        "incident_id": data.get("incident_id", "UNKNOWN"),
        "total_findings": len(findings),
        "findings": findings
    }