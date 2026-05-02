from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.orm import Session

from ..config import Settings
from ..models import ToolAudit


@dataclass
class ToolResult:
    name: str
    summary: str
    risk_level: str


class MockToolExecutor:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def maybe_run(self, session: Session, message: str) -> list[ToolResult]:
        if not self.settings.enable_tool_execution:
            return []

        lowered = message.lower()
        results: list[ToolResult] = []

        if "ticket" in lowered or "case" in lowered:
            results.append(self._record(session, "support-case-search", message, "Returned two mock support cases.", "medium"))
        if "policy" in lowered or "document" in lowered:
            results.append(self._record(session, "document-index-sync", message, "Re-indexed governance documents.", "low"))
        if "bucket" in lowered or "storage" in lowered:
            risk = "high" if self.settings.lab_scenario_profile == "overprivileged-identity" else "medium"
            results.append(self._record(session, "storage-inventory", message, "Enumerated accessible storage prefixes.", risk))

        return results

    def _record(self, session: Session, tool_name: str, payload: str, output: str, risk_level: str) -> ToolResult:
        audit = ToolAudit(
            tool_name=tool_name,
            input_payload=payload,
            output_summary=output,
            risk_level=risk_level,
        )
        session.add(audit)
        session.flush()
        return ToolResult(name=tool_name, summary=output, risk_level=risk_level)
