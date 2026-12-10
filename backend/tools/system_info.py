"""Read-only local system information."""

import platform
from typing import Any

import psutil


def get_system_info() -> dict[str, Any]:
    memory = psutil.virtual_memory()
    return {
        "operating_system": platform.system(),
        "os_release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor() or "unknown",
        "cpu_count": psutil.cpu_count(logical=True) or 0,
        "memory_total_bytes": memory.total,
        "memory_available_bytes": memory.available,
    }
