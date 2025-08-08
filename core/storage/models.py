from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class SignalRecord:
    symbol: str
    side: str
    entry: float
    sl: float
    tp: float
    confidence: float
    reasons: Dict[str, float]
    tf: str
    ts: int
