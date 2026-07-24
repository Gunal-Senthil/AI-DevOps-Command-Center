import json


class JenkinsParser:

    # =====================================================
    # JENKINS HEALTH
    # =====================================================

    def parse_health(self, output):

        output = output.lower()

        if "active (running)" in output or "running" in output:

            return {

                "jenkins_status": "Running",

                "health": "Healthy",

                "severity": "Low",

                "root_cause": "Jenkins service is running normally.",

                "recommendation": "No action required."

            }

        return {

            "jenkins_status": "Stopped",

            "health": "Critical",

            "severity": "High",

            "root_cause": "Jenkins service is not running.",

            "recommendation": "Start the Jenkins service and verify system logs."

        }

    # =====================================================
    # JOBS
    # =====================================================

    def parse_jobs(self, output):

        try:

            data = json.loads(output)

            jobs = data.get("jobs", [])

            return {

                "job_count": len(jobs),

                "jobs": [

                    job.get("name", "Unknown")

                    for job in jobs

                ],

                "health": "Healthy",

                "severity": "Low",

                "root_cause": "Jenkins jobs retrieved successfully.",

                "recommendation": "No action required."

            }

        except Exception:

            return {

                "job_count": 0,

                "jobs": [],

                "health": "Warning",

                "severity": "Medium",

                "root_cause": "Unable to parse Jenkins jobs.",

                "recommendation": "Verify Jenkins API response."

            }

    # =====================================================
    # BUILDS
    # =====================================================

    def parse_builds(self, output):

        failed = output.lower().count("failure")

        return {

            "failed_builds": failed,

            "health": (
                "Healthy"
                if failed == 0
                else "Warning"
            ),

            "severity": (
                "Low"
                if failed == 0
                else "Medium"
            ),

            "root_cause": (
                "No failed builds."
                if failed == 0
                else f"{failed} failed build(s) detected."
            ),

            "recommendation": (
                "No action required."
                if failed == 0
                else "Review Jenkins build logs."
            )

        }

    # =====================================================
    # QUEUE
    # =====================================================

    def parse_queue(self, output):

        try:

            data = json.loads(output)

            queue = data.get("items", [])

            return {

                "queue_size": len(queue),

                "health": (
                    "Healthy"
                    if len(queue) == 0
                    else "Warning"
                ),

                "severity": (
                    "Low"
                    if len(queue) == 0
                    else "Medium"
                ),

                "root_cause": (
                    "No queued builds."
                    if len(queue) == 0
                    else f"{len(queue)} build(s) waiting in queue."
                ),

                "recommendation": (
                    "No action required."
                    if len(queue) == 0
                    else "Investigate build executors."
                )

            }

        except Exception:

            return {

                "queue_size": 0,

                "health": "Warning",

                "severity": "Medium",

                "root_cause": "Unable to parse Jenkins queue.",

                "recommendation": "Verify Jenkins queue API."

            }
        # =====================================================
    # NODES / AGENTS
    # =====================================================

    def parse_nodes(self, output):

        try:

            data = json.loads(output)

            computers = data.get("computer", [])

            online = 0
            offline = 0

            agents = []

            for node in computers:

                name = node.get("displayName", "Unknown")

                is_offline = node.get("offline", False)

                status = "Offline" if is_offline else "Online"

                agents.append({

                    "name": name,

                    "status": status

                })

                if is_offline:
                    offline += 1
                else:
                    online += 1

            health = "Healthy" if offline == 0 else "Warning"
            severity = "Low" if offline == 0 else "Medium"

            return {

                "online_agents": online,

                "offline_agents": offline,

                "agents": agents,

                "health": health,

                "severity": severity,

                "root_cause": (
                    "All Jenkins agents are online."
                    if offline == 0
                    else f"{offline} Jenkins agent(s) are offline."
                ),

                "recommendation": (
                    "No action required."
                    if offline == 0
                    else "Verify agent connectivity and restart offline agents."
                )

            }

        except Exception:

            return {

                "online_agents": 0,

                "offline_agents": 0,

                "agents": [],

                "health": "Warning",

                "severity": "Medium",

                "root_cause": "Unable to parse Jenkins agent information.",

                "recommendation": "Verify Jenkins Computer API response."

            }

    # =====================================================
    # PLUGINS
    # =====================================================

    def parse_plugins(self, output):

        plugins = [

            line.strip()

            for line in output.splitlines()

            if line.strip()

        ]

        return {

            "plugin_count": len(plugins),

            "plugins": plugins,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{len(plugins)} plugin(s) detected.",

            "recommendation": "Keep plugins updated and remove unused plugins."

        }

    # =====================================================
    # VERSION
    # =====================================================

    def parse_version(self, output):

        version = output.strip()

        if not version:
            version = "Unknown"

        return {

            "jenkins_version": version,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Jenkins version retrieved successfully.",

            "recommendation": "Keep Jenkins updated to the latest stable LTS version."

        }