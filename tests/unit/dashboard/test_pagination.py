"""Authenticated cursor tests."""

import pytest

from datapulse.dashboard.pagination import Cursor, CursorCodec


def test_cursor_round_trip_and_tamper_rejection() -> None:
    codec = CursorCodec(b"test-secret")
    cursor = Cursor(completed_at="2026-07-18T10:30:00Z", run_id="run-1")
    token = codec.encode(cursor)

    assert codec.decode(token) == cursor
    with pytest.raises(ValueError, match="signature"):
        codec.decode(f"{token[:-1]}A")
