from typing import Dict, Any, Optional
from ..interfaces.base import IExecutor
from .models import OrderIntent, ExecutionReport

class DisabledExecutor(IExecutor):
    def __init__(self, name: str):
        self.name = name
    def place_order(self, intent: Dict[str, Any]) -> Dict[str, Any]:
        return {"status":"disabled","message":f"执行未启用：{self.name}"}
    def cancel_order(self, order_id: str) -> Dict[str, Any]:
        return {"status":"disabled","message":f"撤单未启用：{self.name}"}
    def get_positions(self) -> list:
        return []

class ExecutionRouter:
    def __init__(self, executors: Optional[Dict[str, IExecutor]] = None):
        self.executors: Dict[str, IExecutor] = executors or {
            "longbridge": DisabledExecutor("longbridge"),
            "binance": DisabledExecutor("binance"),
            "okx": DisabledExecutor("okx"),
            "hyperliquid": DisabledExecutor("hyperliquid"),
        }
    def register(self, name: str, executor: IExecutor):
        self.executors[name] = executor
    def submit(self, intent: OrderIntent) -> ExecutionReport:
        ex = self.executors.get(intent.exchange)
        if not ex:
            return ExecutionReport(status="rejected", message=f"未知交易所: {intent.exchange}")
        res = ex.place_order(intent.__dict__)
        return ExecutionReport(status=res.get("status","disabled"), message=res.get("message","ok"), order_id=res.get("order_id"), extra=res)
