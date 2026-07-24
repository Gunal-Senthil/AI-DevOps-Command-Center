class DockerParser:

    # =====================================================
    # RUNNING / ALL CONTAINERS
    # =====================================================

    def parse_containers(self, output):

        lines = output.splitlines()

        if len(lines) <= 1:

            return {

                "running_containers": 0,

                "containers": [],

                "health": "Warning",

                "severity": "Medium",

                "root_cause": "No running containers detected.",

                "recommendation": "Start the required containers."

            }

        containers = []

        for line in lines[1:]:

            parts = line.split()

            if len(parts) < 7:
                continue

            containers.append({

                "container_id": parts[0],

                "image": parts[1],

                "status": " ".join(parts[4:6]),

                "name": parts[-1]

            })

        return {

            "running_containers": len(containers),

            "containers": containers,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Docker containers are running normally.",

            "recommendation": "No action required."

        }
    # =====================================================
    # IMAGES
    # =====================================================

    def parse_images(self, output):

        count = max(len(output.splitlines()) - 1, 0)

        return {

            "image_count": count,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{count} Docker image(s) available.",

            "recommendation": "Remove unused images periodically to save disk space."

        }

    # =====================================================
    # CONTAINER STATS
    # =====================================================

    def parse_stats(self, output):

        lines = output.splitlines()

        if len(lines) <= 1:

            return {

                "container_count": 0,

                "stats": [],

                "health": "Warning",

                "severity": "Medium",

                "root_cause": "No running containers found for statistics.",

                "recommendation": "Start containers before collecting Docker stats."

            }

        stats = []

        for line in lines[1:]:

            parts = line.split()

            if len(parts) < 7:
                continue

            stats.append({

                "container": parts[0],

                "cpu": parts[2],

                "memory": parts[3],

                "memory_percent": parts[6]

            })

        return {

            "container_count": len(stats),

            "stats": stats,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Docker container statistics collected successfully.",

            "recommendation": "Monitor containers with consistently high CPU or memory usage."

        }

    # =====================================================
    # NETWORKS
    # =====================================================

    def parse_networks(self, output):

        count = max(len(output.splitlines()) - 1, 0)

        return {

            "network_count": count,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{count} Docker network(s) configured.",

            "recommendation": "Verify container connectivity across networks."

        }

    # =====================================================
    # VOLUMES
    # =====================================================

    def parse_volumes(self, output):

        count = max(len(output.splitlines()) - 1, 0)

        return {

            "volume_count": count,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": f"{count} Docker volume(s) available.",

            "recommendation": "Remove unused volumes to reclaim storage."

        }
    # =====================================================
    # DOCKER VERSION
    # =====================================================

    def parse_version(self, output):

        version = output.strip()

        if not version:
            version = "Unknown"

        return {

            "docker_version": version,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Docker version retrieved successfully.",

            "recommendation": "Keep Docker updated to the latest stable release."

        }

    # =====================================================
    # DOCKER INFO
    # =====================================================

    def parse_info(self, output):

        info = output.strip()

        return {

            "docker_info": info,

            "health": "Healthy",

            "severity": "Low",

            "root_cause": "Docker daemon is responding normally.",

            "recommendation": "Monitor Docker daemon health and resource usage."

        }

    # =====================================================
    # ALL CONTAINERS
    # =====================================================

    def parse_all_containers(self, output):

        return self.parse_containers(output)

    # =====================================================
    # STOPPED CONTAINERS
    # =====================================================

    def parse_stopped_containers(self, output):

        lines = output.splitlines()

        if len(lines) <= 1:

            return {

                "stopped_containers": 0,

                "containers": [],

                "health": "Healthy",

                "severity": "Low",

                "root_cause": "No stopped containers found.",

                "recommendation": "No action required."

            }

        containers = []

        for line in lines[1:]:

            parts = line.split()

            if len(parts) < 7:
                continue

            containers.append({

                "container_id": parts[0],

                "image": parts[1],

                "status": " ".join(parts[4:6]),

                "name": parts[-1]

            })

        return {

            "stopped_containers": len(containers),

            "containers": containers,

            "health": "Warning",

            "severity": "Medium",

            "root_cause": f"{len(containers)} stopped container(s) detected.",

            "recommendation": "Remove unused stopped containers or restart the required ones."

        }