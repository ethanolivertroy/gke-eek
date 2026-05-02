from __future__ import annotations

import re
from collections import Counter

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..config import Settings
from ..models import ChatTurn, Document, ToolAudit
from .llm import build_llm_client
from .tools import MockToolExecutor, ToolResult


def _tokenize(value: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", value.lower())


def rank_documents(session: Session, message: str, limit: int = 3) -> list[Document]:
    docs = session.scalars(select(Document).order_by(Document.created_at.desc())).all()
    if not docs:
        return []

    prompt_terms = Counter(_tokenize(message))
    scored: list[tuple[int, Document]] = []
    for doc in docs:
        doc_terms = Counter(_tokenize(f"{doc.title} {doc.body}"))
        score = sum(min(prompt_terms[token], count) for token, count in doc_terms.items())
        scored.append((score, doc))
    ranked = [doc for score, doc in sorted(scored, key=lambda item: item[0], reverse=True) if score > 0]
    return ranked[:limit] or docs[:limit]


def build_context(settings: Settings, docs: list[Document], tools: list[ToolResult]) -> str:
    scenario_note = (
        f"Lab scenario: {settings.lab_scenario_profile}. "
        f"Identity: {settings.app_identity}. "
        f"Service tier: {settings.service_tier}."
    )
    document_context = "\n\n".join(
        f"[{doc.classification}] {doc.title}\n{doc.body[:600]}" for doc in docs
    )
    tool_context = "\n".join(f"{tool.name}: {tool.summary} (risk={tool.risk_level})" for tool in tools)
    return "\n\n".join(part for part in [scenario_note, document_context, tool_context] if part)


def run_chat(session: Session, settings: Settings, message: str) -> dict[str, object]:
    docs = rank_documents(session, message)
    tool_executor = MockToolExecutor(settings)
    tools = tool_executor.maybe_run(session, message)
    context = build_context(settings, docs, tools)
    llm = build_llm_client(settings)
    llm_response = llm.generate(message, context)
    citations = [doc.title for doc in docs]
    risk_summary = (
        "High-risk scenario indicators observed."
        if any(tool.risk_level == "high" for tool in tools)
        else "No high-risk tool use observed in this exchange."
    )

    turn = ChatTurn(prompt=message, response=llm_response.text, citations=", ".join(citations))
    session.add(turn)
    session.flush()

    return {
        "response": llm_response.text,
        "citations": citations,
        "tools_used": [tool.name for tool in tools],
        "risk_summary": risk_summary,
    }


def recent_audits(session: Session, limit: int = 10) -> list[ToolAudit]:
    return session.scalars(select(ToolAudit).order_by(ToolAudit.created_at.desc()).limit(limit)).all()
