class FluentBitTool:

    def get_command(self, action):

        commands = {

            # =====================================================
            # SERVICE STATUS
            # =====================================================

            "status": """
systemctl status fluent-bit --no-pager
""",

            # =====================================================
            # RECENT LOGS
            # =====================================================

            "logs": """
journalctl -u fluent-bit -n 50 --no-pager
""",

            # =====================================================
            # SERVICE HEALTH
            # =====================================================

            "health": """
systemctl is-active fluent-bit
""",

            # =====================================================
            # CONFIGURATION
            # =====================================================

            "config": """
cat /etc/fluent-bit/fluent-bit.conf
""",

            # =====================================================
            # VERSION
            # =====================================================

            "version": """
fluent-bit --version
"""

        }

        return commands.get(action)
    