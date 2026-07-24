class IncidentAgent:

    def investigate(self, question, reports):

        summary = []

        overall_health = "Healthy"
        overall_severity = "Low"

        recommendations = []

        # =====================================================
        # Counters
        # =====================================================

        not_ready_nodes = 0
        pending_pods = 0
        failed_pods = 0
        unhealthy_deployments = 0

        high_cpu = False
        high_memory = False
        high_disk = False

        stopped_containers = 0

        failed_builds = 0
        offline_agents = 0
        queue_size = 0
        jenkins_down = False

        # ---------------- Monitoring ----------------

        down_prometheus_targets = 0
        grafana_down = False
        elastic_warning = False
        fluentbit_down = False

        # =====================================================
        # Parse Reports
        # =====================================================

        for name, report in reports.items():

            parsed = report.get("parsed")

            if parsed:

                # ---------------- Kubernetes ----------------

                if "not_ready_nodes" in parsed:

                    not_ready_nodes += parsed["not_ready_nodes"]

                    if parsed["not_ready_nodes"] > 0:

                        overall_health = "Warning"
                        overall_severity = "High"

                if "pending" in parsed:

                    pending_pods += parsed["pending"]

                    if pending_pods > 0:

                        overall_health = "Warning"

                if "failed" in parsed:

                    failed_pods += parsed["failed"]

                    if failed_pods > 0:

                        overall_health = "Critical"
                        overall_severity = "Critical"

                if "unhealthy_deployments" in parsed:

                    unhealthy_deployments += parsed["unhealthy_deployments"]

                    if unhealthy_deployments > 0:

                        overall_health = "Warning"

                        if overall_severity != "Critical":
                            overall_severity = "High"

                # ---------------- Linux ----------------

                if "cpu_usage" in parsed:

                    if parsed["cpu_usage"] >= 90:

                        high_cpu = True
                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                if "memory_usage" in parsed:

                    if parsed["memory_usage"] >= 90:

                        high_memory = True
                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                if "highest_disk_usage" in parsed:

                    if parsed["highest_disk_usage"] >= 90:

                        high_disk = True
                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Docker ----------------

                if "running_containers" in parsed:

                    if parsed.get("health") != "Healthy":

                        stopped_containers = parsed["running_containers"]

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Jenkins ----------------

                if "jenkins_status" in parsed:

                    if parsed["jenkins_status"] != "Running":

                        jenkins_down = True

                        overall_health = "Critical"
                        overall_severity = "Critical"

                if "failed_builds" in parsed:

                    failed_builds += parsed["failed_builds"]

                    if failed_builds > 0:

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                if "offline_agents" in parsed:

                    offline_agents += parsed["offline_agents"]

                    if offline_agents > 0:

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                if "queue_size" in parsed:

                    queue_size += parsed["queue_size"]

                    if queue_size > 0:

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Prometheus ----------------

                if "down_targets" in parsed:

                    down_prometheus_targets += parsed["down_targets"]

                    if down_prometheus_targets > 0:

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Grafana ----------------

                if "datasources" in parsed:

                    if parsed.get("health") != "Healthy":

                        grafana_down = True

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Elasticsearch ----------------

                if "indices" in parsed:

                    if parsed.get("health") == "Warning":

                        elastic_warning = True

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Fluent Bit ----------------

                if "log_lines" in parsed:

                    if parsed.get("health") != "Healthy":

                        fluentbit_down = True

                        overall_health = "Warning"

                        if overall_severity == "Low":
                            overall_severity = "Medium"

                # ---------------- Recommendation ----------------

                if "recommendation" in parsed:

                    recommendations.append(
                        parsed["recommendation"]
                    )

            summary.append(
                f"{name.upper()} REPORT:\n{report['analysis']}"
            )
            # =====================================================
        # Root Cause
        # =====================================================

        root_causes = []

        if not_ready_nodes:
            root_causes.append(
                f"- {not_ready_nodes} Kubernetes node(s) are NotReady."
            )

        if pending_pods:
            root_causes.append(
                f"- {pending_pods} pod(s) are Pending."
            )

        if failed_pods:
            root_causes.append(
                f"- {failed_pods} pod(s) have Failed."
            )

        if unhealthy_deployments:
            root_causes.append(
                f"- {unhealthy_deployments} deployment(s) are unhealthy."
            )

        if high_cpu:
            root_causes.append(
                "- CPU usage is above 90%."
            )

        if high_memory:
            root_causes.append(
                "- Memory usage is above 90%."
            )

        if high_disk:
            root_causes.append(
                "- Disk usage is above 90%."
            )

        if stopped_containers:
            root_causes.append(
                "- Docker containers require attention."
            )

        if jenkins_down:
            root_causes.append(
                "- Jenkins service is not running."
            )

        if failed_builds:
            root_causes.append(
                f"- {failed_builds} Jenkins build(s) failed."
            )

        if offline_agents:
            root_causes.append(
                f"- {offline_agents} Jenkins agent(s) are offline."
            )

        if queue_size:
            root_causes.append(
                f"- {queue_size} build(s) waiting in Jenkins queue."
            )

        # ---------------- Prometheus ----------------

        if down_prometheus_targets:
            root_causes.append(
                f"- {down_prometheus_targets} Prometheus target(s) are DOWN."
            )

        # ---------------- Grafana ----------------

        if grafana_down:
            root_causes.append(
                "- Grafana health check indicates a problem."
            )

        # ---------------- Elasticsearch ----------------

        if elastic_warning:
            root_causes.append(
                "- Elasticsearch cluster health is degraded."
            )

        # ---------------- Fluent Bit ----------------

        if fluentbit_down:
            root_causes.append(
                "- Fluent Bit service is unhealthy."
            )

        if not root_causes:
            root_causes.append(
                "- No major issues detected."
            )

        # =====================================================
        # Remove Duplicate Recommendations
        # =====================================================

        recommendations = list(dict.fromkeys(recommendations))

        # =====================================================
        # Final Summary
        # =====================================================

        final_report = "\n\n".join(summary)

        return f"""
================ INCIDENT REPORT ================

Question:
{question}

Overall Health : {overall_health}
Severity       : {overall_severity}

--------------------------------

Root Cause

{chr(10).join(root_causes)}

--------------------------------

Recommendations

{chr(10).join('- ' + r for r in recommendations) if recommendations else '- No recommendations'}

--------------------------------

Detailed Analysis

{final_report}

=================================================
"""