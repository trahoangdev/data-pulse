"""Loopback-only Uvicorn process launcher."""

from __future__ import annotations

import secrets
import socket
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

import uvicorn

from datapulse.dashboard.app import create_app
from datapulse.dashboard.config import LOOPBACK_HOSTS, DashboardConfig


def _open_when_ready(url: str) -> None:
    health_url = f"{url}/api/v1/health"
    for _ in range(50):
        try:
            with urllib.request.urlopen(health_url, timeout=0.2) as response:
                if response.status == 200:
                    webbrowser.open(url)
                    return
        except OSError:
            time.sleep(0.1)


def run_dashboard(
    *,
    state_dir: Path,
    host: str,
    port: int,
    open_browser: bool,
) -> None:
    """Run the packaged dashboard on a pre-bound loopback socket."""

    if host not in LOOPBACK_HOSTS:
        raise ValueError("Dashboard host must be 127.0.0.1 or ::1.")
    family = socket.AF_INET6 if host == "::1" else socket.AF_INET
    sock = socket.socket(family, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(2048)
    actual_port = int(sock.getsockname()[1])
    url_host = f"[{host}]" if family == socket.AF_INET6 else host
    url = f"http://{url_host}:{actual_port}"

    config = DashboardConfig(
        state_directory=state_dir.resolve(),
        host=host,
        port=actual_port,
        csrf_token=secrets.token_urlsafe(32),
    )
    app = create_app(config)
    print(f"DataPulse dashboard: {url}")
    print(f"State directory: {config.state_directory}")
    if open_browser:
        threading.Thread(target=_open_when_ready, args=(url,), daemon=True).start()
    server = uvicorn.Server(uvicorn.Config(app, log_level="info"))
    server.run(sockets=[sock])
