from typing import List, Dict, Any
from ....core.interfaces.base import IBacktestEngine, Bar

class SimpleBarBacktestEngine(IBacktestEngine):
    def __init__(self, enabled: bool = False):
        self.enabled = enabled
    def run(self, signals: List[Dict[str, Any]], bars: List[Bar]) -> Dict[str, Any]:
        return {"enabled": self.enabled, "status": "disabled" if not self.enabled else "ok", "message": "回测脚手架（未实现）"}
