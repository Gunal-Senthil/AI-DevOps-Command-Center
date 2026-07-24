from ssh_tools import run


def cpu_usage():
    return run("top -bn1 | head -5")


def memory_usage():
    return run("free -h")


def disk_usage():
    return run("df -h")


def uptime():
    return run("uptime")


def processes():
    return run("ps aux --sort=-%mem | head -10")


def failed_services():
    return run("systemctl --failed")


def running_services():
    return run("systemctl list-units --type=service --state=running")