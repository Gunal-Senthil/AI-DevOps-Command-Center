from models.task import Task


class Orchestrator:

    def build_tasks(self, question):

        question = question.lower().strip()

        # =====================================================
        # Kubernetes Cluster Health
        # =====================================================

        if "cluster" in question and "health" in question:

            return [
                Task(tool="kubernetes", action="nodes"),
                Task(tool="kubernetes", action="pods"),
                Task(tool="kubernetes", action="deployments"),
                Task(tool="kubernetes", action="services"),
                Task(tool="linux", action="cpu"),
                Task(tool="linux", action="memory"),
                Task(tool="linux", action="disk"),
            ]

        # =====================================================
        # Monitoring Health
        # =====================================================

        if (
            "monitoring" in question
            or "observability" in question
            or ("prometheus" in question and "health" in question)
            or ("grafana" in question and "health" in question)
            or ("elasticsearch" in question and "health" in question)
            or ("fluentbit" in question and "health" in question)
            or ("fluent bit" in question and "health" in question)
        ):

            return [
                Task(tool="prometheus", action="targets"),
                Task(tool="grafana", action="health"),
                Task(tool="elasticsearch", action="health"),
                Task(tool="fluentbit", action="status"),
            ]

        # =====================================================
        # Docker Health
        # =====================================================

        if "docker" in question and "health" in question:

            return [
                Task(tool="docker", action="containers"),
                Task(tool="docker", action="stats"),
                Task(tool="docker", action="images"),
                Task(tool="docker", action="version"),
            ]

        # =====================================================
        # Jenkins Health
        # =====================================================

        if "jenkins" in question and "health" in question:

            return [
                Task(tool="jenkins", action="health"),
                Task(tool="jenkins", action="jobs"),
                Task(tool="jenkins", action="queue"),
                Task(tool="jenkins", action="nodes"),
            ]

        # =====================================================
        # Overall Infrastructure Health
        # =====================================================

        if any(
            word in question
            for word in [
                "overall",
                "system status",
                "check everything",
                "infrastructure health",
            ]
        ):

            return [
                Task(tool="linux", action="cpu"),
                Task(tool="linux", action="memory"),
                Task(tool="linux", action="disk"),
                Task(tool="linux", action="uptime"),

                Task(tool="kubernetes", action="nodes"),
                Task(tool="kubernetes", action="pods"),
                Task(tool="kubernetes", action="deployments"),

                Task(tool="prometheus", action="targets"),
                Task(tool="grafana", action="health"),
                Task(tool="elasticsearch", action="health"),
                Task(tool="fluentbit", action="status"),

                Task(tool="docker", action="containers"),
                Task(tool="docker", action="stats"),

                Task(tool="jenkins", action="health"),
                Task(tool="jenkins", action="queue"),
            ]

        # =====================================================
        # Linux
        # =====================================================

        if "running services" in question:
            return [
                Task(tool="linux", action="running_services")
            ]

        linux_commands = {

            "cpu": "cpu",
            "memory": "memory",
            "disk": "disk",
            "uptime": "uptime",
            "processes": "processes",
            "process": "processes",
        }

        tasks = []

        for keyword, action in linux_commands.items():

            if keyword in question:
                tasks.append(
                    Task(tool="linux", action=action)
                )

        # =====================================================
        # Kubernetes
        # =====================================================

        k8s_commands = {

            "nodes": "nodes",
            "pods": "pods",
            "deployments": "deployments",
            "services": "services",
            "events": "events",
            "failed pods": "failed_pods",
        }

        for keyword, action in k8s_commands.items():

            if keyword in question:

                tasks.append(
                    Task(tool="kubernetes", action=action)
                )

        # =====================================================
        # Prometheus
        # =====================================================

        if "prometheus" in question:

            if "targets" in question:

                tasks.append(
                    Task(tool="prometheus", action="targets")
                )

            elif "config" in question:

                tasks.append(
                    Task(tool="prometheus", action="config")
                )

            else:

                tasks.append(
                    Task(tool="prometheus", action="health")
                )
                # =====================================================
        # Grafana
        # =====================================================

        if "grafana" in question:

            if "datasource" in question or "datasources" in question:

                tasks.append(
                    Task(tool="grafana", action="datasources")
                )

            elif "version" in question:

                tasks.append(
                    Task(tool="grafana", action="version")
                )

            else:

                tasks.append(
                    Task(tool="grafana", action="health")
                )

        # =====================================================
        # Elasticsearch
        # =====================================================

        if "elasticsearch" in question:

            if "nodes" in question:

                tasks.append(
                    Task(tool="elasticsearch", action="nodes")
                )

            elif "indices" in question:

                tasks.append(
                    Task(tool="elasticsearch", action="indices")
                )

            else:

                tasks.append(
                    Task(tool="elasticsearch", action="health")
                )

        # =====================================================
        # Fluent Bit
        # =====================================================

        if "fluentbit" in question or "fluent bit" in question:

            if "logs" in question:

                tasks.append(
                    Task(tool="fluentbit", action="logs")
                )

            else:

                tasks.append(
                    Task(tool="fluentbit", action="status")
                )

        # =====================================================
        # Docker
        # =====================================================

        if "docker" in question:

            if "containers" in question:

                tasks.append(
                    Task(tool="docker", action="containers")
                )

            elif "stopped" in question:

                tasks.append(
                    Task(tool="docker", action="stopped")
                )

            elif "images" in question:

                tasks.append(
                    Task(tool="docker", action="images")
                )

            elif "stats" in question:

                tasks.append(
                    Task(tool="docker", action="stats")
                )

            elif "networks" in question:

                tasks.append(
                    Task(tool="docker", action="networks")
                )

            elif "volumes" in question:

                tasks.append(
                    Task(tool="docker", action="volumes")
                )

            elif "version" in question:

                tasks.append(
                    Task(tool="docker", action="version")
                )

            elif "info" in question:

                tasks.append(
                    Task(tool="docker", action="info")
                )

            else:

                tasks.append(
                    Task(tool="docker", action="containers")
                )

        # =====================================================
        # Jenkins
        # =====================================================

        if "jenkins" in question:

            if "jobs" in question:

                tasks.append(
                    Task(tool="jenkins", action="jobs")
                )

            elif "build" in question or "builds" in question:

                tasks.append(
                    Task(tool="jenkins", action="builds")
                )

            elif "queue" in question:

                tasks.append(
                    Task(tool="jenkins", action="queue")
                )

            elif "node" in question or "agent" in question:

                tasks.append(
                    Task(tool="jenkins", action="nodes")
                )

            elif "plugin" in question or "plugins" in question:

                tasks.append(
                    Task(tool="jenkins", action="plugins")
                )

            elif "version" in question:

                tasks.append(
                    Task(tool="jenkins", action="version")
                )

            else:

                tasks.append(
                    Task(tool="jenkins", action="health")
                )

        return tasks