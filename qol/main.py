"""QoL plugin entry point."""

import os
from datetime import datetime

VERSION = "0.1.0"

def register(registry):
    if registry is None:
        return

    def _qol_cmd(_args=None):
        return (
            "qol help:\n"
            "  qol time\n"
            "  qol cwd"
        )

    def _qol_time(_args=None):
        return datetime.now().isoformat(timespec="seconds")

    def _qol_cwd(_args=None):
        return os.getcwd()

    if hasattr(registry, "register_command"):
        registry.register_command("qol", _qol_cmd, "QoL commands")
        registry.register_command("qol.time", _qol_time, "Show local time")
        registry.register_command("qol.cwd", _qol_cwd, "Show current directory")
