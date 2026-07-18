"""Pipeline interface assembled milestone by milestone."""

from __future__ import annotations

from dataclasses import dataclass

from datapulse.orchestration.context import RunContext
from datapulse.orchestration.exit_codes import ExitCode


@dataclass(frozen=True, slots=True)
class PipelineResult:
    """Minimal terminal result returned to CLI adapters."""

    run_id: str
    exit_code: ExitCode
    report_path: str | None


class Pipeline:
    """Source-to-report orchestration entry point."""

    def run(self, context: RunContext) -> PipelineResult:
        """Run all configured stages."""

        raise NotImplementedError("Pipeline behavior is introduced by M1A tasks.")
