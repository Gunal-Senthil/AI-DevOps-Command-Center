from parsers.kubernetes_parser import KubernetesParser
from parsers.linux_parser import LinuxParser
from parsers.monitoring_parser import MonitoringParser
from parsers.docker_parser import DockerParser
from parsers.jenkins_parser import JenkinsParser


class ParserManager:

    def __init__(self):

        self.k8s = KubernetesParser()
        self.linux = LinuxParser()
        self.monitor = MonitoringParser()
        self.docker = DockerParser()
        self.jenkins = JenkinsParser()

    def parse(self, tool, action, output):

        try:

            # =====================================================
            # Linux
            # =====================================================

            if tool == "linux":

                if action == "cpu":
                    return self.linux.parse_cpu(output)

                elif action == "memory":
                    return self.linux.parse_memory(output)

                elif action == "disk":
                    return self.linux.parse_disk(output)

                elif action == "uptime":
                    return self.linux.parse_uptime(output)

                elif action == "processes":
                    return self.linux.parse_processes(output)

                elif action == "running_services":
                    return self.linux.parse_running_services(output)

            # =====================================================
            # Kubernetes
            # =====================================================

            elif tool == "kubernetes":

                if action == "nodes":
                    return self.k8s.parse_nodes(output)

                elif action == "pods":
                    return self.k8s.parse_pods(output)

                elif action == "deployments":
                    return self.k8s.parse_deployments(output)

                elif action == "services":
                    return self.k8s.parse_services(output)

                elif action == "events":
                    return self.k8s.parse_events(output)

                elif action == "failed_pods":
                    return self.k8s.parse_failed_pods(output)
                # =====================================================
            # Prometheus
            # =====================================================

            elif tool == "prometheus":

                if action == "targets":
                    return self.monitor.parse_prometheus(output)

                elif action == "health":
                    return self.monitor.parse_prometheus_health(output)

                elif action == "config":
                    return self.monitor.parse_prometheus_config(output)

            # =====================================================
            # Grafana
            # =====================================================

            elif tool == "grafana":

                if action == "health":
                    return self.monitor.parse_grafana(output)

                elif action == "version":
                    return self.monitor.parse_grafana_version(output)

                elif action == "datasources":
                    return self.monitor.parse_grafana_datasources(output)

            # =====================================================
            # Elasticsearch
            # =====================================================

            elif tool == "elasticsearch":

                if action == "health":
                    return self.monitor.parse_elasticsearch(output)

                elif action == "nodes":
                    return self.monitor.parse_elasticsearch_nodes(output)

                elif action == "indices":
                    return self.monitor.parse_elasticsearch_indices(output)

            # =====================================================
            # Fluent Bit
            # =====================================================

            elif tool == "fluentbit":

                if action == "status":
                    return self.monitor.parse_fluentbit(output)

                elif action == "logs":
                    return self.monitor.parse_fluentbit_logs(output)
                # =====================================================
            # Docker
            # =====================================================

            elif tool == "docker":

                if action in ["containers", "all_containers", "stopped"]:
                    return self.docker.parse_containers(output)

                elif action == "images":
                    return self.docker.parse_images(output)

                elif action == "stats":
                    return self.docker.parse_stats(output)

                elif action == "networks":
                    return self.docker.parse_networks(output)

                elif action == "volumes":
                    return self.docker.parse_volumes(output)

                elif action == "version":
                    return self.docker.parse_version(output)

                elif action == "info":
                    return self.docker.parse_info(output)

            # =====================================================
            # Jenkins
            # =====================================================

            elif tool == "jenkins":

                if action == "health":
                    return self.jenkins.parse_health(output)

                elif action == "jobs":
                    return self.jenkins.parse_jobs(output)

                elif action == "builds":
                    return self.jenkins.parse_builds(output)

                elif action == "queue":
                    return self.jenkins.parse_queue(output)

                elif action == "nodes":
                    return self.jenkins.parse_nodes(output)

                elif action == "plugins":
                    return self.jenkins.parse_plugins(output)

                elif action == "version":
                    return self.jenkins.parse_version(output)

            return None

        except Exception as e:

            print("=" * 60)
            print("PARSER ERROR")
            print("=" * 60)
            print(f"Tool   : {tool}")
            print(f"Action : {action}")
            print(f"Error  : {e}")
            print("=" * 60)

            return None