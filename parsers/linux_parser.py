import re


class LinuxParser:

    # =====================================================
    # CPU
    # =====================================================

    def parse_cpu(self, output):

        match = re.search(r'([\d.]+)\s*id', output)

        if not match:
            return None

        idle = float(match.group(1))
        usage = round(100 - idle, 1)

        if usage < 70:
            health = "Healthy"
            severity = "Low"
        elif usage < 90:
            health = "Warning"
            severity = "Medium"
        else:
            health = "Critical"
            severity = "High"

        return {

            "cpu_usage": usage,
            "cpu_idle": idle,

            "health": health,
            "severity": severity,

            "root_cause": f"CPU utilization is {usage}%",

            "recommendation": (
                "No action required."
                if health == "Healthy"
                else "Investigate high CPU usage and identify resource-intensive processes."
            )

        }

    # =====================================================
    # MEMORY
    # =====================================================

    def parse_memory(self, output):

        for line in output.splitlines():

            if line.startswith("Mem:"):

                parts = line.split()

                if len(parts) < 7:
                    return None

                total = parts[1]
                used = parts[2]
                free = parts[3]
                shared = parts[4]
                buff_cache = parts[5]
                available = parts[6]

                def to_mb(value):

                    if value.endswith("Gi"):
                        return float(value[:-2]) * 1024

                    if value.endswith("Mi"):
                        return float(value[:-2])

                    if value.endswith("Ki"):
                        return float(value[:-2]) / 1024

                    try:
                        return float(value)
                    except ValueError:
                        return 0

                total_mb = to_mb(total)
                used_mb = to_mb(used)

                if total_mb == 0:
                    return None

                usage = round((used_mb / total_mb) * 100, 1)

                if usage < 70:
                    health = "Healthy"
                    severity = "Low"
                elif usage < 90:
                    health = "Warning"
                    severity = "Medium"
                else:
                    health = "Critical"
                    severity = "High"

                return {

                    "total_memory": total,
                    "used_memory": used,
                    "free_memory": free,
                    "available_memory": available,
                    "shared_memory": shared,
                    "buff_cache": buff_cache,

                    "memory_usage": usage,

                    "health": health,
                    "severity": severity,

                    "root_cause": f"Memory usage is {usage}%",

                    "recommendation": (
                        "No action required."
                        if health == "Healthy"
                        else "Check running applications and memory-intensive processes."
                    )

                }

        return None
    # =====================================================
    # DISK
    # =====================================================

    def parse_disk(self, output):

        lines = output.splitlines()

        disks = []
        highest_usage = 0

        ignored = {
            "tmpfs",
            "devtmpfs",
            "overlay",
            "shm",
            "udev"
        }

        for line in lines[1:]:

            parts = line.split()

            if len(parts) < 6:
                continue

            filesystem = parts[0]

            if filesystem in ignored:
                continue

            size = parts[1]
            used = parts[2]
            available = parts[3]
            usage = parts[4]
            mount = parts[5]

            try:
                usage_percent = int(usage.replace("%", ""))
            except ValueError:
                continue

            highest_usage = max(highest_usage, usage_percent)

            disks.append({

                "filesystem": filesystem,
                "size": size,
                "used": used,
                "available": available,
                "usage": usage,
                "mount": mount

            })

        if highest_usage < 70:
            health = "Healthy"
            severity = "Low"
        elif highest_usage < 90:
            health = "Warning"
            severity = "Medium"
        else:
            health = "Critical"
            severity = "High"

        return {

            "highest_disk_usage": highest_usage,

            "health": health,
            "severity": severity,

            "root_cause": f"Highest disk utilization is {highest_usage}%",

            "recommendation": (
                "No action required."
                if health == "Healthy"
                else "Remove unnecessary files or extend disk capacity."
            ),

            "disks": disks

        }

    # =====================================================
    # UPTIME
    # =====================================================

    def parse_uptime(self, output):

        uptime = output.strip()

        return {

            "uptime": uptime,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Linux server is running normally.",

            "recommendation": "No action required."

        }
    # =====================================================
    # PROCESSES
    # =====================================================

    def parse_processes(self, output):

        lines = output.splitlines()

        processes = []

        for line in lines[1:]:

            parts = line.split(None, 10)

            if len(parts) < 11:
                continue

            processes.append({

                "user": parts[0],
                "pid": parts[1],
                "cpu": parts[2],
                "memory": parts[3],
                "command": parts[10]

            })

        return {

            "process_count": len(processes),

            "top_processes": processes,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": (
                f"{len(processes)} running process(es) analyzed."
            ),

            "recommendation": (
                "Review processes with high CPU or memory usage if performance issues occur."
            )

        }

    # =====================================================
    # RUNNING SERVICES
    # =====================================================

    def parse_running_services(self, output):

        lines = output.splitlines()

        services = []

        for line in lines[1:]:

            parts = line.split()

            if len(parts) < 5:
                continue

            services.append({

                "service": parts[0],
                "state": parts[3]

            })

        return {

            "service_count": len(services),

            "running_services": services,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": (
                f"{len(services)} active service(s) detected."
            ),

            "recommendation": (
                "Ensure all critical services remain in the running state."
            )

        }