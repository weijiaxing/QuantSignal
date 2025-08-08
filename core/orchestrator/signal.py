from dataclasses import dataclass
from typing import Dict

@dataclass
class Signal:
    symbol: str
    side: str
    entry: float
    sl: float
    tp: float
    confidence: float
    tf: str
    reasons: Dict[str, float]
