"""Dashboard content security policy tests."""

from __future__ import annotations

import base64
import hashlib
from pathlib import Path

from datapulse.dashboard.security import inline_script_hashes


def test_inline_script_hashes_cover_exported_bootstrap_code(tmp_path: Path) -> None:
    script = 'self.__next_f.push([1,"bootstrap"])'
    (tmp_path / "index.html").write_text(
        f'<script src="/bundle.js"></script><script>{script}</script>',
        encoding="utf-8",
    )
    expected = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()

    assert inline_script_hashes(tmp_path) == (f"'sha256-{expected}'",)
