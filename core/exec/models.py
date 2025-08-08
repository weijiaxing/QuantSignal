from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, Optional

class OrderSide(str, Enum):
    BUY = "buy"
    SELL = "sell"

class OrderType(str, Enum):
    MARKET = "market"
    LIMIT = "limit"

@dataclass
class OrderIntent:
    exchange: str
    symbol: str
    side: OrderSide
    qty: float
    order_type: OrderType = OrderType.MARKET
    price: Optional[float] = None
    metadata: Optional[Dict[str, Any]] = None

@dataclass
class ExecutionReport:
    status: str
    message: str
    order_id: Optional[str] = None
    extra: Optional[Dict[str, Any]] = None
