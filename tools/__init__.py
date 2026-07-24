from .linux_tools import *
from .kubernetes_tools import *
from .linux_tools import *

TOOLS = {
    "cpu_usage": cpu_usage,
    "memory_usage": memory_usage,
    "disk_usage": disk_usage,
    "uptime": uptime,
    "processes": processes,
    "failed_services": failed_services,
    "running_services": running_services,
}
