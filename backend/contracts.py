"""Versioned message and REX event contracts shared by every execution path.

Model-generated and local responses use the same Message shape; every
execution attempt produces one RexEvent. Bump the schema constant when a
field is added, removed or changes meaning, together with the matching
Literal annotation (tests check that they agree).
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field

MESSAGE_SCHEMA = 2
REX_SCHEMA = 3

# Single-user defaults. Every record carries an owner and workspace from day one so that
# later multi-workspace or multi-user modes need no migration of stored data (threat model S7).
LOCAL_PRINCIPAL = "local"
DEFAULT_WORKSPACE = "default"

Route = Literal["local", "provider", "hybrid"]
# "blocked": refused by a policy (e.g. a spending limit) before any provider call was made.
Status = Literal["success", "failure", "blocked"]
# How inference_cost_usd was obtained. "actual" includes a known zero (no provider call made).
CostBasis = Literal["actual", "estimated", "unavailable", "simulated"]


def new_id() -> str:
    return str(uuid4())


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True)
class Scope:
    """Who an execution runs for. Set by the server from the authenticated session, never by the client."""

    principal_id: str = LOCAL_PRINCIPAL
    workspace_id: str = DEFAULT_WORKSPACE


class Message(BaseModel):
    schema_version: Literal[2] = MESSAGE_SCHEMA
    id: str = Field(default_factory=new_id)
    principal_id: str
    workspace_id: str
    origin: Literal["local", "provider"]
    kind: Literal["text"] = "text"
    execution_id: str
    text: str


class RexEvent(BaseModel):
    """Application-level execution record. Metadata only: no prompts, content or credentials.

    Adding a field requires updating REX_FIELDS in the tests, which guard against content fields.
    """

    schema_version: Literal[3] = REX_SCHEMA
    event_id: str = Field(default_factory=new_id)
    execution_id: str
    request_id: str | None = None
    principal_id: str
    workspace_id: str
    timestamp: str = Field(default_factory=utc_now)
    route: Route
    operation: str
    status: Status
    duration_ms: float
    provider_calls: int
    inference_cost_usd: float | None
    cost_basis: CostBasis
    # Short code on failure: exception class name or a policy code such as "budget_exceeded"; never exception text.
    error: str | None = None
