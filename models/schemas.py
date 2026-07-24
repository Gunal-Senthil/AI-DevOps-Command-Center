from pydantic import BaseModel
from typing import Callable

from devops_tools import *
from linux_tools import *

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_nodes",
            "description": "List Kubernetes nodes",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_pods",
            "description": "List Kubernetes pods in all namespaces",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cpu_usage",
            "description": "Check Linux CPU usage",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "memory_usage",
            "description": "Check Linux memory usage",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "disk_usage",
            "description": "Check Linux disk usage",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "uptime",
            "description": "Check Linux uptime",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    }
]