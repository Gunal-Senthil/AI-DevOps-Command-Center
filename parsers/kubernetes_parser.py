import re


class KubernetesParser:

    # =====================================================
    # NODES
    # =====================================================

    def parse_nodes(self, output):

        ready = 0
        not_ready = 0
        unknown = 0

        lines = output.splitlines()[1:]

        for line in lines:

            cols = re.split(r"\s+", line.strip())

            if len(cols) < 2:
                continue

            status = cols[1]

            if status == "Ready":
                ready += 1

            elif status == "NotReady":
                not_ready += 1

            else:
                unknown += 1

        total = ready + not_ready + unknown

        if not_ready == 0 and unknown == 0:

            health = "Healthy"
            severity = "Low"

        else:

            health = "Warning"
            severity = "High"

        return {

            "total_nodes": total,

            "ready_nodes": ready,

            "not_ready_nodes": not_ready,

            "unknown_nodes": unknown,

            "health": health,

            "severity": severity,

            "root_cause": (
                "All Kubernetes nodes are Ready."
                if health == "Healthy"
                else f"{not_ready} NotReady node(s), {unknown} Unknown node(s)."
            ),

            "recommendation": (
                "No action required."
                if health == "Healthy"
                else "Check kubelet status and node conditions."
            )

        }

    # =====================================================
    # PODS
    # =====================================================

    def parse_pods(self, output):

        running = 0
        pending = 0
        terminating = 0
        completed = 0
        failed = 0

        failure_states = [

            "CrashLoopBackOff",

            "ImagePullBackOff",

            "ErrImagePull",

            "Error",

            "OOMKilled",

            "CreateContainerConfigError",

            "RunContainerError",

            "ContainerCreating"

        ]

        for line in output.splitlines()[1:]:

            if "Running" in line:

                running += 1

            elif "Pending" in line:

                pending += 1

            elif "Completed" in line:

                completed += 1

            elif "Terminating" in line:

                terminating += 1

            elif any(state in line for state in failure_states):

                failed += 1

        if failed > 0:

            health = "Critical"

            severity = "Critical"

        elif pending > 0 or terminating > 0:

            health = "Warning"

            severity = "Medium"

        else:

            health = "Healthy"

            severity = "Low"

        return {

            "running": running,

            "pending": pending,

            "completed": completed,

            "terminating": terminating,

            "failed": failed,

            "health": health,

            "severity": severity,

            "root_cause": (
                "All pods are healthy."
                if health == "Healthy"
                else "One or more pods require attention."
            ),

            "recommendation": (
                "No action required."
                if health == "Healthy"
                else "Inspect pod events and logs."
            )

        }
    # =====================================================
    # DEPLOYMENTS
    # =====================================================

    def parse_deployments(self, output):

        healthy = 0
        unhealthy = 0

        deployments = []

        lines = output.splitlines()[1:]

        for line in lines:

            cols = line.split()

            if len(cols) < 6:
                continue

            namespace = cols[0]
            name = cols[1]
            ready = cols[2]

            try:

                ready_count, desired = ready.split("/")

                ready_count = int(ready_count)
                desired = int(desired)

            except ValueError:

                continue

            deployments.append({

                "namespace": namespace,

                "name": name,

                "ready": ready_count,

                "desired": desired

            })

            if ready_count < desired:

                unhealthy += 1

            else:

                healthy += 1

        return {

            "healthy_deployments": healthy,

            "unhealthy_deployments": unhealthy,

            "deployments": deployments,

            "health": (
                "Healthy"
                if unhealthy == 0
                else "Warning"
            ),

            "severity": (
                "Low"
                if unhealthy == 0
                else "High"
            ),

            "root_cause": (
                "All deployments are healthy."
                if unhealthy == 0
                else f"{unhealthy} deployment(s) have unavailable replicas."
            ),

            "recommendation": (
                "No action required."
                if unhealthy == 0
                else "Inspect deployment status, ReplicaSets and pod events."
            )

        }

    # =====================================================
    # SERVICES
    # =====================================================

    def parse_services(self, output):

        services = []

        lines = output.splitlines()[1:]

        for line in lines:

            cols = line.split()

            if len(cols) < 5:
                continue

            namespace = cols[0]
            name = cols[1]
            svc_type = cols[2]
            cluster_ip = cols[3]
            ports = cols[4]

            external_ip = cols[5] if len(cols) > 5 else "-"

            services.append({

                "namespace": namespace,

                "name": name,

                "type": svc_type,

                "cluster_ip": cluster_ip,

                "external_ip": external_ip,

                "ports": ports

            })

        return {

            "service_count": len(services),

            "services": services,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{len(services)} Kubernetes service(s) discovered.",

            "recommendation": "Verify that critical services are reachable."

        }
    # =====================================================
    # EVENTS
    # =====================================================

    def parse_events(self, output):

        lines = output.strip().splitlines()

        if len(lines) <= 1:

            return {

                "event_count": 0,

                "events": [],

                "health": "Healthy",

                "severity": "Low",

                "root_cause": "No Kubernetes events found.",

                "recommendation": "No action required."

            }

        events = []

        warning_count = 0

        for line in lines[1:]:

            cols = line.split(None, 4)

            if len(cols) < 5:
                continue

            event = {

                "type": cols[0],

                "reason": cols[1],

                "object": cols[2],

                "age": cols[3],

                "message": cols[4]

            }

            events.append(event)

            if cols[0].lower() == "warning":
                warning_count += 1

        health = "Healthy" if warning_count == 0 else "Warning"
        severity = "Low" if warning_count == 0 else "Medium"

        return {

            "event_count": len(events),

            "warning_events": warning_count,

            "events": events,

            "health": health,

            "severity": severity,

            "root_cause": (
                "No warning events detected."
                if warning_count == 0
                else f"{warning_count} warning event(s) detected."
            ),

            "recommendation": (
                "No action required."
                if warning_count == 0
                else "Review warning events using 'kubectl describe' or 'kubectl get events'."
            )

        }

    # =====================================================
    # FAILED PODS
    # =====================================================

    def parse_failed_pods(self, output):

        failed_states = [

            "CrashLoopBackOff",

            "ImagePullBackOff",

            "ErrImagePull",

            "Error",

            "OOMKilled",

            "CreateContainerConfigError",

            "RunContainerError",

            "ContainerCreating",

            "Pending"

        ]

        failed_pods = []

        for line in output.splitlines()[1:]:

            if any(state in line for state in failed_states):

                cols = line.split()

                if len(cols) < 4:
                    continue

                failed_pods.append({

                    "namespace": cols[0],

                    "pod": cols[1],

                    "status": cols[3]

                })

        count = len(failed_pods)

        return {

            "failed_pod_count": count,

            "failed_pods": failed_pods,

            "health": "Healthy" if count == 0 else "Critical",

            "severity": "Low" if count == 0 else "High",

            "root_cause": (
                "No failed pods detected."
                if count == 0
                else f"{count} failed pod(s) detected."
            ),

            "recommendation": (
                "No action required."
                if count == 0
                else "Inspect pod logs and events to determine the failure cause."
            )

        }