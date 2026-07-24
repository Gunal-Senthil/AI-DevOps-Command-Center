class ElasticsearchTool:

    def get_command(self, action):

        commands = {

            # =====================================================
            # CLUSTER HEALTH
            # =====================================================

            "health": """
curl -s http://localhost:9200/_cluster/health?pretty
""",

            # =====================================================
            # NODES
            # =====================================================

            "nodes": """
curl -s http://localhost:9200/_cat/nodes?v
""",

            # =====================================================
            # INDICES
            # =====================================================

            "indices": """
curl -s http://localhost:9200/_cat/indices?v
""",

            # =====================================================
            # CLUSTER STATS
            # =====================================================

            "stats": """
curl -s http://localhost:9200/_cluster/stats?pretty
""",

            # =====================================================
            # SHARDS
            # =====================================================

            "shards": """
curl -s http://localhost:9200/_cat/shards?v
""",

            # =====================================================
            # ALLOCATION
            # =====================================================

            "allocation": """
curl -s http://localhost:9200/_cat/allocation?v
"""

        }

        return commands.get(action)