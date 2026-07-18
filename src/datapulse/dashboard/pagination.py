"""Opaque dashboard cursor scaffold."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
from dataclasses import dataclass
from typing import cast


@dataclass(frozen=True, slots=True)
class Cursor:
    """Decoded stable ordering tuple."""

    completed_at: str
    run_id: str


class CursorCodec:
    """Authenticate opaque cursor payloads."""

    def __init__(self, secret: bytes) -> None:
        self._secret = secret

    def encode(self, cursor: Cursor) -> str:
        payload = json.dumps(
            {"completed_at": cursor.completed_at, "run_id": cursor.run_id},
            separators=(",", ":"),
            sort_keys=True,
        ).encode()
        signature = hmac.new(self._secret, payload, hashlib.sha256).digest()
        return base64.urlsafe_b64encode(signature + payload).rstrip(b"=").decode()

    def decode(self, token: str) -> Cursor:
        padding = "=" * (-len(token) % 4)
        packed = base64.urlsafe_b64decode(token + padding)
        signature, payload = packed[:32], packed[32:]
        expected = hmac.new(self._secret, payload, hashlib.sha256).digest()
        if not hmac.compare_digest(signature, expected):
            raise ValueError("Invalid cursor signature.")
        value: object = json.loads(payload)
        if not isinstance(value, dict):
            raise ValueError("Invalid cursor payload.")
        mapping = cast(dict[str, object], value)
        completed_at = mapping.get("completed_at")
        run_id = mapping.get("run_id")
        if not isinstance(completed_at, str) or not isinstance(run_id, str):
            raise ValueError("Invalid cursor values.")
        return Cursor(completed_at=completed_at, run_id=run_id)
