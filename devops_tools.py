from ssh_tools import run

def get_nodes():
    return run("kubectl get nodes")

def get_pods():
    return run("kubectl get pods -A")

def get_deployments():
    return run("kubectl get deployments -A")

def get_namespaces():
    return run("kubectl get namespaces")

def get_services():
    return run("kubectl get svc -A")

def describe_pod(name):
    return run(f"kubectl describe pod {name} -A")

def pod_logs(name):
    return run(f"kubectl logs {name} -A")

def cluster_info():
    return run("kubectl cluster-info")

def top_nodes():
    return run("kubectl top nodes")

def top_pods():
    return run("kubectl top pods -A")

def get_events():
    return run("kubectl get events -A --sort-by=.lastTimestamp")

def get_pv():
    return run("kubectl get pv")

def get_pvc():
    return run("kubectl get pvc -A")

def get_ingress():
    return run("kubectl get ingress -A")

def get_storageclass():
    return run("kubectl get storageclass")