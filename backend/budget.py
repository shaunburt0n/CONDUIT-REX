"""User-configurable spending limits (threat model S4, roadmap Phase 1 "configurable spending safeguards").

Limits are read from <data>/config/budget.json if it exists. An invalid file stops the server
from starting rather than silently falling back to defaults. A limit of null means "no limit".
"""
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

LimitAction = Literal["block", "ask"]


class BudgetPolicy(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    # Placeholder defaults, deliberately low; the product lead is to agree real defaults.
    per_request_usd: float | None = Field(default=0.25, ge=0)
    daily_usd: float | None = Field(default=1.00, ge=0)
    monthly_usd: float | None = Field(default=10.00, ge=0)
    # What happens when a limit would be exceeded or the cost cannot be estimated.
    on_limit: LimitAction = "ask"

    @classmethod
    def load(cls, path: Path) -> "BudgetPolicy":
        if not path.exists():
            return cls()
        # utf-8-sig tolerates the byte-order mark some Windows editors add.
        return cls.model_validate(json.loads(path.read_text(encoding="utf-8-sig")))


def limit_reason(policy: BudgetPolicy, estimate_usd: float | None, spent_today: float, spent_month: float) -> str | None:
    """Return why a call would break a limit, or None if it fits. Unknown cost is never assumed to fit."""
    if estimate_usd is None:
        return "unknown_cost"
    if policy.per_request_usd is not None and estimate_usd > policy.per_request_usd:
        return "per_request_limit"
    if policy.daily_usd is not None and spent_today + estimate_usd > policy.daily_usd:
        return "daily_limit"
    if policy.monthly_usd is not None and spent_month + estimate_usd > policy.monthly_usd:
        return "monthly_limit"
    return None
