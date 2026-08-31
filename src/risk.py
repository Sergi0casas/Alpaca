"""Deterministic risk gates. These gates must be checked before every order."""

from dataclasses import dataclass


@dataclass(frozen=True)
class RiskCheck:
    approved: bool
    reason: str


def allow_new_position(*, open_positions: int, max_open_positions: int) -> RiskCheck:
    """Block an entry when the position limit is already reached."""
    if open_positions >= max_open_positions:
        return RiskCheck(False, "Maximum number of open positions reached.")
    return RiskCheck(True, "Position-count gate passed.")
