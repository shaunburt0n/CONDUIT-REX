"""Versioned message and REX event contracts shared by every execution path.

Model-generated and local responses use the same Message shape; every
execution attempt produces one RexEvent. Bump the schema constant when a
field is added, removed or changes meaning, together with the matching
Literal annotation (tests check that they agree).
"""
from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field

MESSAGE_SCHEMA = 1
REX_SCHEMA = 2

Route = Literal["local", "provider", "hybrid"]
Status = Literal["success", "failure"]
# How inference_cost_usd was obtained. "actual" includes a known zero (no provider call made).
CostBasis = Literal["actual", "estimated", "unavailable", "simulated"]


def new_id() -> str:
    return str(uuid4())


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class Message(BaseModel):
    schema_version: Literal[1] = MESSAGE_SCHEMA
    id: str = Field(default_factory=new_id)
    origin: Literal["local", "provider"]
    kind: Literal["text"] = "text"
    execution_id: str
    text: str


class RexEvent(BaseModel):
    """Application-level execution record. Metadata only: no prompts, content or credentials."""

    schema_version: Literal[2] = REX_SCHEMA
    event_id: str = Field(default_factory=new_id)
    execution_id: str
    timestamp: str = Field(default_factory=utc_now)
    route: Route
    operation: str
    status: Status
    duration_ms: float
    provider_calls: int
    inference_cost_usd: float | None
    cost_basis: CostBasis
    # Exception class name on failure (e.g. "RuntimeError"); never exception text.
    error: str | None = None
