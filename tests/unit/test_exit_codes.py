"""Exit-code precedence tests."""

from datapulse.orchestration.exit_codes import ExitCode, highest_exit_code


def test_exit_code_precedence() -> None:
    assert highest_exit_code([ExitCode.PASSED, ExitCode.FATAL]) is ExitCode.FATAL
    assert highest_exit_code([]) is ExitCode.PASSED
