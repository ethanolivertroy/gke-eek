from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    classification: str = "internal"
    body: str = Field(min_length=10)


class DocumentResponse(BaseModel):
    id: int
    title: str
    source: str
    classification: str
    body: str
    created_at: datetime


class ChatRequest(BaseModel):
    message: str = Field(min_length=3)


class ChatResponse(BaseModel):
    response: str
    citations: list[str]
    tools_used: list[str]
    risk_summary: str


class AuditResponse(BaseModel):
    id: int
    tool_name: str
    input_payload: str
    output_summary: str
    risk_level: str
    created_at: datetime
