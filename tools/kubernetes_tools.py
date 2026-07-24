from utils.ssh import run


# =====================================================
# NODES
# =====================================================

def get_nodes():
    return run("kubectl get nodes -o wide")


# =====================================================
# PODS
# =====================================================

def get_pods():
    return run("kubectl get pods -A")


# =====================================================
# DEPLOYMENTS
# =====================================================

def get_deployments():
    return run("kubectl get deployments -A")


# =====================================================
# SERVICES
# =====================================================

def get_services():
    return run("kubectl get svc -A")


# =====================================================
# NAMESPACES
# =====================================================

def get_namespaces():
    return run("kubectl get namespaces")
# =====================================================
# EVENTS
# =====================================================

def get_events():
    return run("kubectl get events -A --sort-by=.lastTimestamp")


# =====================================================
# FAILED PODS
# =====================================================

def get_failed_pods():
    return run(
        "kubectl get pods -A | grep -E 'CrashLoopBackOff|ImagePullBackOff|ErrImagePull|Error|OOMKilled|Pending'"
    )


# =====================================================
# CONFIGMAPS
# =====================================================

def get_configmaps():
    return run("kubectl get configmaps -A")


# =====================================================
# SECRETS
# =====================================================

def get_secrets():
    return run("kubectl get secrets -A")


# =====================================================
# PERSISTENT VOLUMES
# =====================================================

def get_pvs():
    return run("kubectl get pv")
# =====================================================
# PERSISTENT VOLUME CLAIMS
# =====================================================

def get_pvcs():
    return run("kubectl get pvc -A")


# =====================================================
# DAEMONSETS
# =====================================================

def get_daemonsets():
    return run("kubectl get daemonsets -A")


# =====================================================
# STATEFULSETS
# =====================================================

def get_statefulsets():
    return run("kubectl get statefulsets -A")


# =====================================================
# INGRESS
# =====================================================

def get_ingress():
    return run("kubectl get ingress -A")


# =====================================================
# STORAGE CLASSES
# =====================================================

def get_storageclasses():
    return run("kubectl get storageclass")