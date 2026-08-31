"""Strategy logic: return a proposed spread or abstain."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class TradeDecision:
    action: Literal["PROPOSE_TRADE", "NO_TRADE"]
    rationale: str


def decide() -> TradeDecision:
    """Produce a conservative default until a strategy is implemented."""
    return TradeDecision(
        action="NO_TRADE",
        rationale="No strategy signal has been implemented yet; fail closed.",
    )
