"""Narrow configured-format preflight tests."""

from pathlib import Path

from datapulse.parsers.format_detection import detect_format


def test_detects_csv_and_xlsx_prefixes(tmp_path: Path) -> None:
    csv_path = tmp_path / "source.csv"
    xlsx_path = tmp_path / "source.xlsx"
    csv_path.write_bytes(b"name,value\nA,1\n")
    xlsx_path.write_bytes(b"PK\x03\x04placeholder")

    assert detect_format(csv_path) == "csv"
    assert detect_format(xlsx_path) == "xlsx"
