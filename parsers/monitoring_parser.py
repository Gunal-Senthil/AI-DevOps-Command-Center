import json


class MonitoringParser:

    # =====================================================
    # Prometheus
    # =====================================================

    def parse_prometheus(self, output):

        try:

            data = json.loads(output)

            active = 0
            down = 0

            for target in data["data"]["activeTargets"]:

                if target["health"] == "up":
                    active += 1
                else:
                    down += 1

            health = "Healthy" if down == 0 else "Critical"
            severity = "Low" if down == 0 else "High"

            return {

                "active_targets": active,
                "down_targets": down,

                "health": health,
                "severity": severity,

                "root_cause": (
                    "All Prometheus targets are UP."
                    if down == 0
                    else f"{down} Prometheus target(s) are DOWN."
                ),

                "recommendation": (
                    "No action required."
                    if down == 0
                    else "Verify scrape configuration and target availability."
                )

            }

        except Exception:

            return None

    def parse_prometheus_health(self, output):

        return self.parse_prometheus(output)

    def parse_prometheus_config(self, output):

        return {

            "config_loaded": True,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Prometheus configuration loaded successfully.",

            "recommendation": "No action required."

        }
    # =====================================================
    # Grafana
    # =====================================================

    def parse_grafana(self, output):

        if "ok" in output.lower():

            return {

                "health": "Healthy",

                "severity": "Low",

                "status": "Running",

                "root_cause": "Grafana service is responding normally.",

                "recommendation": "No action required."

            }

        return {

            "health": "Critical",

            "severity": "High",

            "status": "Stopped",

            "root_cause": "Grafana is not responding.",

            "recommendation": "Restart Grafana service."

        }

    def parse_grafana_version(self, output):

        version = output.strip()

        if not version:
            version = "Unknown"

        return {

            "version": version,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Grafana version retrieved successfully.",

            "recommendation": "Keep Grafana updated."

        }

    def parse_grafana_datasources(self, output):

        lines = output.strip().splitlines()

        datasources = max(len(lines) - 1, 0)

        return {

            "datasources": datasources,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{datasources} datasource(s) configured.",

            "recommendation": "Verify all datasources are connected."

        }
    # =====================================================
    # Elasticsearch
    # =====================================================

    def parse_elasticsearch(self, output):

        if '"status"' not in output:
            return None

        if '"green"' in output:

            health = "Healthy"
            severity = "Low"

        elif '"yellow"' in output:

            health = "Warning"
            severity = "Medium"

        else:

            health = "Critical"
            severity = "High"

        return {

            "health": health,

            "severity": severity,

            "root_cause": f"Cluster status is {health}.",

            "recommendation": (
                "No action required."
                if health == "Healthy"
                else "Check Elasticsearch shard allocation."
            )

        }

    def parse_elasticsearch_nodes(self, output):

        count = len(output.strip().splitlines())

        return {

            "nodes": count,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{count} Elasticsearch node(s) detected.",

            "recommendation": "Verify all nodes remain connected."

        }

    def parse_elasticsearch_indices(self, output):

        count = len(output.strip().splitlines())

        return {

            "indices": count,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{count} index/indices found.",

            "recommendation": "Review index lifecycle and storage usage."

        }

    # =====================================================
    # Fluent Bit
    # =====================================================

    def parse_fluentbit(self, output):

        if "running" in output.lower():

            return {

                "health": "Healthy",

                "severity": "Low",

                "status": "Running",

                "root_cause": "Fluent Bit service is running.",

                "recommendation": "No action required."

            }

        return {

            "health": "Critical",

            "severity": "High",

            "status": "Stopped",

            "root_cause": "Fluent Bit service is stopped.",

            "recommendation": "Restart Fluent Bit service."

        }

    def parse_fluentbit_logs(self, output):

        lines = len(output.strip().splitlines())

        return {

            "log_lines": lines,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{lines} log line(s) collected.",

            "recommendation": "Inspect logs for warnings or errors if needed."

        }