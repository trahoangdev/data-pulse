"""State ID shape tests."""

import re
from datetime import UTC, datetime

from datapulse.state.ids import new_state_id


def test_state_id_shape() -> None:
    value = new_state_id(datetime(2026, 7, 18, 10, 30, 0, 123456, tzinfo=UTC))
    assert re.fullmatch(r"20260718T103000123456Z-[0-9a-f]{32}", value)
