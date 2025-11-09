from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Page01Inputs:
    """Immutable bundle for the user-selected stock query parameters."""
    symbol: str
    start_date: date
    end_date: date
