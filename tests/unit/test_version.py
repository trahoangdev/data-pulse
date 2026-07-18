"""Version and package smoke tests."""

from datapulse import __version__


def test_version_is_pep440_scaffold() -> None:
    assert __version__ == "0.0.0"
