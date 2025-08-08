from typing import Dict, Any, List
from ...interfaces.base import IExecutor

class HyperliquidOrderExecutor(IExecutor):
    """脚手架：返回 disabled，后续接入真实API"""
    def place_order(self, intent: Dict[str, Any]) -> Dict[str, Any]:
        return {"status":"disabled","message":"执行未启用（脚手架）","intent":intent}
    def cancel_order(self, order_id: str) -> Dict[str, Any]:
        return {"status":"disabled","message":"撤单未启用（脚手架）","order_id":order_id}
    def get_positions(self) -> List[Dict[str, Any]]:
        return []
