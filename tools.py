from devops_tools import *
from linux_tools import *

TOOLS = {
    # Kubernetes
    "get_nodes": get_nodes,
    "get_pods": get_pods,
    "get_deployments": get_deployments,
    "get_namespaces": get_namespaces,
    "get_services": get_services,

    # Linux
    "cpu_usage": cpu_usage,
    "memory_usage": memory_usage,
    "disk_usage": disk_usage,
    "uptime": uptime,
    "processes": processes,
    "failed_services": failed_services,
    "running_services": running_services,
}