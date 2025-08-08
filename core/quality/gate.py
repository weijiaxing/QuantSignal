# -*- coding: utf-8 -*-
from typing import Dict, Optional, Tuple
from ..orchestrator.signal import Signal

class QualityGate:
    """质量门：拦截低质量信号，并给出中文原因"""
    def __init__(self, cfg: Dict):
        q = cfg.get("quality_gate", {})
        self.min_conf = q.get("min_confidence", 70)
        self.min_rr = q.get("min_rr", 1.6)

    def evaluate(self, signal: Optional[Signal]) -> Tuple[bool, str]:
        if signal is None:
            return False, "无有效候选信号"
        rr = abs(signal.tp - signal.entry) / max(1e-6, abs(signal.entry - signal.sl))
        if signal.confidence < self.min_conf:
            return False, f"置信度不足（{signal.confidence:.2f} < {self.min_conf}）"
        if rr < self.min_rr:
            return False, f"风险回报不足（RR={rr:.2f} < {self.min_rr}）"
        return True, "通过"

    def pass_(self, signal: Optional[Signal]) -> bool:
        ok, _ = self.evaluate(signal)
        return ok
