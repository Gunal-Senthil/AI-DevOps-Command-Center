import ollama
import time


class Analyzer:

    def __init__(self, model="qwen2.5:0.5b"):
        self.model = model

    def analyze(self, question, output):

        # =====================================================
        # Parser Output
        # =====================================================

        if isinstance(output, dict):

            # =================================================
            # Multi Tool Output
            # =================================================

            if any(isinstance(v, dict) for v in output.values()):

                report = []

                for section, data in output.items():

                    report.append("")
                    report.append("=" * 20)
                    report.append(section.upper())
                    report.append("=" * 20)

                    report.append(self.analyze(question, data))

                return "\n".join(report)

            report = []

            # =================================================
            # Common
            # =================================================

            if "health" in output:
                report.append(f"Health: {output['health']}")

            if "severity" in output:
                report.append(f"Severity: {output['severity']}")

            # =================================================
            # CPU
            # =================================================

            if "cpu_usage" in output:

                report.append("")
                report.append(f"CPU Usage : {output['cpu_usage']}%")
                report.append(f"CPU Idle  : {output['cpu_idle']}%")

            # =================================================
            # Memory
            # =================================================

            if "total_memory" in output:

                report.append("")
                report.append(f"Memory Usage : {output['memory_usage']}%")
                report.append(f"Total Memory : {output['total_memory']}")
                report.append(f"Used Memory  : {output['used_memory']}")
                report.append(f"Free Memory  : {output['free_memory']}")
                report.append(f"Available    : {output['available_memory']}")
                report.append(f"Buffer/Cache : {output['buff_cache']}")

            # =================================================
            # Disk
            # =================================================

            if "highest_disk_usage" in output:

                report.append("")
                report.append(f"Highest Disk Usage : {output['highest_disk_usage']}%")
                report.append("")

                for disk in output["disks"]:

                    report.append(
                        f"{disk['mount']} | "
                        f"{disk['usage']} | "
                        f"{disk['used']} / {disk['size']}"
                    )

            # =================================================
            # Processes
            # =================================================

            if "top_processes" in output:

                report.append("")
                report.append("Top Processes")
                report.append("")

                for process in output["top_processes"]:

                    report.append(
                        f"PID {process['pid']} | "
                        f"CPU {process['cpu']}% | "
                        f"MEM {process['memory']}% | "
                        f"{process['command']}"
                    )

            # =================================================
            # Running Services
            # =================================================

            if "running_services" in output:

                report.append("")
                report.append(
                    f"Running Services ({output['service_count']})"
                )

                report.append("")

                for service in output["running_services"][:15]:

                    report.append(
                        f"✓ {service['service']}"
                    )

            # =================================================
            # Kubernetes Nodes
            # =================================================

            if "total_nodes" in output:

                report.append("")
                report.append(f"Total Nodes : {output['total_nodes']}")
                report.append(f"Ready Nodes : {output['ready_nodes']}")
                report.append(f"Not Ready   : {output['not_ready_nodes']}")

            # =================================================
            # Deployments
            # =================================================

            if "healthy_deployments" in output:

                report.append("")
                report.append(
                    f"Healthy Deployments   : {output['healthy_deployments']}"
                )

                report.append(
                    f"Unhealthy Deployments : {output['unhealthy_deployments']}"
                )

                report.append("")

                if output["deployments"]:

                    report.append("Affected Deployments")

                    for deployment in output["deployments"]:

                        if deployment["ready"] < deployment["desired"]:

                            report.append(
                                f"- {deployment['namespace']}/"
                                f"{deployment['name']} "
                                f"({deployment['ready']}/"
                                f"{deployment['desired']})"
                            )

            # =================================================
            # Pods
            # =================================================

            if "running" in output:

                report.append("")
                report.append(f"Running Pods      : {output['running']}")
                report.append(f"Pending Pods      : {output['pending']}")
                report.append(f"Terminating Pods  : {output['terminating']}")
                report.append(f"Failed Pods       : {output['failed']}")

            # =================================================
            # Docker Containers
            # =================================================

            if "running_containers" in output:

                report.append("")
                report.append(
                    f"Running Containers : "
                    f"{output['running_containers']}"
                )

                if "containers" in output:

                    report.append("")

                    for container in output["containers"]:

                        report.append(
                            f"{container['name']} | "
                            f"{container['image']} | "
                            f"{container['status']}"
                        )

            # =================================================
            # Docker Images
            # =================================================

            if "image_count" in output:

                report.append("")
                report.append(
                    f"Docker Images : {output['image_count']}"
                )

            # =================================================
            # Docker Networks
            # =================================================

            if "network_count" in output:

                report.append("")
                report.append(
                    f"Docker Networks : {output['network_count']}"
                )

            # =================================================
            # Docker Volumes
            # =================================================

            if "volume_count" in output:

                report.append("")
                report.append(
                    f"Docker Volumes : {output['volume_count']}"
                )

            # =================================================
            # Docker Version
            # =================================================

            if "docker_version" in output:

                report.append("")
                report.append(output["docker_version"])

            # =================================================
            # Docker Stats
            # =================================================

            if "docker_stats" in output:

                report.append("")
                report.append("Docker Statistics")
                report.append(output["docker_stats"])

            # =================================================
            # Prometheus
            # =================================================

            if "active_targets" in output:

                report.append("")
                report.append("Prometheus")

                report.append(
                    f"Active Targets : {output['active_targets']}"
                )

                report.append(
                    f"Down Targets   : {output['down_targets']}"
                )

            # =================================================
            # Grafana
            # =================================================

            if "datasources" in output:

                report.append("")
                report.append("Grafana")

                report.append(
                    f"Datasources : {output['datasources']}"
                )

            if "version" in output:

                report.append(
                    f"Version : {output['version']}"
                )

            # =================================================
            # Elasticsearch
            # =================================================

            if "indices" in output:

                report.append("")
                report.append("Elasticsearch")

                report.append(
                    f"Indices : {output['indices']}"
                )

            if "nodes" in output:

                report.append(
                    f"Nodes : {output['nodes']}"
                )

            # =================================================
            # Fluent Bit
            # =================================================

            if "log_lines" in output:

                report.append("")
                report.append("Fluent Bit")

                report.append(
                    f"Log Lines : {output['log_lines']}"
                )

            # =================================================
            # Jenkins
            # =================================================

            if "jenkins_status" in output:

                report.append("")
                report.append(
                    f"Jenkins Status : {output['jenkins_status']}"
                )

            if "job_count" in output:

                report.append(
                    f"Jobs : {output['job_count']}"
                )

            if "failed_builds" in output:

                report.append(
                    f"Failed Builds : {output['failed_builds']}"
                )

            if "queue_size" in output:

                report.append(
                    f"Queue Size : {output['queue_size']}"
                )

            if "online_agents" in output:

                report.append(
                    f"Agents : "
                    f"{output['online_agents']} Online / "
                    f"{output['offline_agents']} Offline"
                )

            if "plugin_count" in output:

                report.append(
                    f"Plugins : {output['plugin_count']}"
                )

            if "jenkins_version" in output:

                report.append(output["jenkins_version"])


                # =================================================
            # Docker Info
            # =================================================

            if "docker_info" in output:

                report.append("")
                report.append("Docker Information")
                report.append(output["docker_info"])

            # =================================================
            # Root Cause
            # =================================================

            if "root_cause" in output:

                report.append("")
                report.append(f"Root Cause : {output['root_cause']}")

            # =================================================
            # Recommendation
            # =================================================

            if "recommendation" in output:

                report.append(
                    f"Recommendation : {output['recommendation']}"
                )

            return "\n".join(report)

        # =====================================================
        # LLM Analysis (Fallback)
        # =====================================================

        print("\n========== OLLAMA DEBUG ==========")
        print("Calling Ollama...")

        start = time.time()

        try:

            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """
You are a Senior DevOps Engineer.

Rules:

- Analyze ONLY the command output.
- Never hallucinate.
- Never invent facts.
- Be concise.
- Mention health if obvious.
- Mention possible root cause.
- Mention recommendation.
"""
                    },
                    {
                        "role": "user",
                        "content": f"""
Question:
{question}

Output:
{output}
"""
                    }
                ]
            )

            elapsed = time.time() - start

            print(f"Ollama completed in {elapsed:.2f} seconds")
            print("==================================\n")

            return response.message.content

        except Exception as e:

            return (
                "AI analysis failed.\n"
                f"Reason: {e}"
            )

