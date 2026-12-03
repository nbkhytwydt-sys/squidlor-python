# squidlor.py
# Single-file client for the Squidlor REST API.
# Drop this file in any project, no package setup needed.
#
#   from squidlor import SquidlorClient
#   c = SquidlorClient("sq_live_...")
#   print(c.get_price("BTC/USD"))
#
# Author: Nora Salah Bakheet
# License: 【entity-MIT¦canonical_name=MIT】

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

import requests

__version__ = "1.0.0"
API_BASE = "https://api.squidlor.com"

# ---- errors ----

class SquidlorError(Exception):
    def __init__(self, msg, status=None, payload=None):
        super().__init__(msg)
        self.status = status
        self.payload = payload

class AuthError(SquidlorError):
    pass

class NotFoundError(SquidlorError):
    pass

class RateLimitError(SquidlorError):
    pass

# ---- models ----

@dataclass(frozen=True)
class Price:
    symbol: str
    value: float
    decimals: int = 8
    updated_at: Optional[str] = None
    source_count: Optional[int] = None

    @classmethod
    def from_api(cls, symbol, data):
        raw = data.get("price", data.get("value"))
        if raw is None:
            raise SquidlorError(f"bad price payload for {symbol}: {data!r}")
        return cls(
            symbol=symbol,
            value=float(raw),
            decimals=int(data.get("decimals", 8)),
            updated_at=data.get("updatedAt", data.get("timestamp
