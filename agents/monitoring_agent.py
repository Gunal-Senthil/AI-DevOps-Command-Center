class MonitoringAgent:

    def investigate(self, reports):

        findings = []

        for name, report in reports.items():

            parsed = report.get("parsed")

            if not parsed:
                continue

            health = parsed.get("health", "Unknown")
            severity = parsed.get("severity", "Unknown")

            findings.append({
                "component": name,
                "health": health,
                "severity": severity
            })

        return findings