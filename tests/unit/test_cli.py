"""CLI scaffold smoke tests."""

from typer.testing import CliRunner

from datapulse.cli.app import app

runner = CliRunner()


def test_version_command() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert result.stdout.strip() == "datapulse 0.0.0"


def test_missing_spec_is_expected_fatal() -> None:
    result = runner.invoke(app, ["check", "missing.yaml"])
    assert result.exit_code == 2
    assert "Specification not found" in result.output
