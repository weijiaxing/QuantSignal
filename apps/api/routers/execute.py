from fastapi import APIRouter
from pydantic import BaseModel
from enum import Enum
from typing import Optional
from core.exec.router import ExecutionRouter
from core.exec.models import OrderSide, OrderType, OrderIntent

router = APIRouter(prefix="/exec", tags=["execute"])
router_state = {"router": ExecutionRouter()}

class OrderIn(BaseModel):
    exchange: str
    symbol: str
    side: OrderSide
    qty: float
    order_type: OrderType = OrderType.MARKET
    price: Optional[float] = None

@router.post("/orders")
def place_order(order: OrderIn):
    intent = OrderIntent(**order.dict())
    rep = router_state["router"].submit(intent)
    return {"status": rep.status, "message": rep.message, "order_id": rep.order_id, "extra": rep.extra}
