"""Copy a verified Next.js static export into the Python package."""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "web" / "out"
TARGET = ROOT / "src" / "datapulse" / "dashboard" / "static"
MANIFEST = TARGET / "asset-manifest.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    index = SOURCE / "index.html"
    if not index.is_file():
        raise SystemExit("Dashboard export missing. Run `pnpm --dir web build` first.")

    if TARGET.exists():
        for child in TARGET.iterdir():
            if child.name == ".gitkeep":
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    TARGET.mkdir(parents=True, exist_ok=True)

    files: dict[str, str] = {}
    for source in sorted(path for path in SOURCE.rglob("*") if path.is_file()):
        relative = source.relative_to(SOURCE)
        destination = TARGET / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        files[relative.as_posix()] = sha256(destination)

    MANIFEST.write_text(
        json.dumps({"schema_version": "1", "files": files}, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"Synced {len(files)} dashboard assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
