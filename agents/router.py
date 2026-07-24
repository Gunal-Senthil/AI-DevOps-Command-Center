from tools.linux_tools import *
from tools.kubernetes_tools import *

# Monitoring
from tools.prometheus import PrometheusTool
from tools.grafana import GrafanaTool
from tools.elasticsearch import ElasticsearchTool
from tools.fluent import FluentBitTool

# Docker
from tools.docker import DockerTool

# Jenkins
from tools.jenkins import JenkinsTool

from utils.ssh import run


class Router:

    def __init__(self):

        # Monitoring
        self.prometheus = PrometheusTool()
        self.grafana = GrafanaTool()
        self.elasticsearch = ElasticsearchTool()
        self.fluentbit = FluentBitTool()

        # Docker
        self.docker = DockerTool()

        # Jenkins
        self.jenkins = JenkinsTool()

    def execute(self, plan):

        tool = plan["tool"]
        action = plan["action"]

        # ====================================================
        # Linux
        # ====================================================

        if tool == "linux":

            if action == "cpu":
                return cpu_usage()

            elif action == "memory":
                return memory_usage()

            elif action == "disk":
                return disk_usage()

            elif action == "uptime":
                return uptime()

            elif action == "processes":
                return processes()

            elif action == "running_services":
                return running_services()

        # ====================================================
        # Kubernetes
        # ====================================================

        elif tool == "kubernetes":

            if action == "nodes":
                return get_nodes()

            elif action == "pods":
                return get_pods()

            elif action == "deployments":
                return get_deployments()

            elif action == "services":
                return get_services()

            elif action == "namespaces":
                return get_namespaces()

            elif action == "events":
                return get_events()

            elif action == "failed_pods":
                return get_failed_pods()

        # ====================================================
        # Prometheus
        # ====================================================

        elif tool == "prometheus":

            command = self.prometheus.get_command(action)

            if command:
                return run(command)

        # ====================================================
        # Grafana
        # ====================================================

        elif tool == "grafana":

            command = self.grafana.get_command(action)

            if command:
                return run(command)

        # ====================================================
        # Elasticsearch
        # ====================================================

        elif tool == "elasticsearch":

            command = self.elasticsearch.get_command(action)

            if command:
                return run(command)

        # ====================================================
        # Fluent Bit
        # ====================================================

        elif tool == "fluentbit":

            command = self.fluentbit.get_command(action)

            if command:
                return run(command)

        # ====================================================
        # Docker
        # ====================================================

        elif tool == "docker":

            command = self.docker.get_command(action)

            if command:
                return run(command)

        # ====================================================
        # Jenkins
        # ====================================================

        elif tool == "jenkins":

            command = self.jenkins.get_command(action)

            if command:
                return run(command)

        return f"Unknown tool/action: {tool}/{action}"