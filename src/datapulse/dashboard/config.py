"""Immutable local-dashboard configuration."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

LOOPBACK_HOSTS = frozenset({"127.0.0.1", "::1"})


@dataclass(frozen=True, slots=True)
class DashboardConfig:
    """Resolved configuration for one dashboard process."""

    state_directory: Path
    host: str = "127.0.0.1"
    port: int = 8765
    csrf_token: str = ""

    def __post_init__(self) -> None:
        if self.host not in LOOPBACK_HOSTS:
            raise ValueError("Dashboard host must be a loopback address.")
        if not 0 <= self.port <= 65535:
            raise ValueError("Dashboard port must be between 0 and 65535.")
