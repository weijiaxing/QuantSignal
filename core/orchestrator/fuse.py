# -*- coding: utf-8 -*-
from typing import List, Optional
from ..interfaces.base import CandidateSignal
from .signal import Signal

class FusionEngine:
    """简单融合：多数方向 + 平均得分；SL/TP 按固定比例示意"""
    def fuse(self, cands: List[CandidateSignal], price: float) -> Optional[Signal]:
        if not cands:
            return None
        sides = [c.side for c in cands]
        side = max(set(sides), key=sides.count)
        score = sum(c.score for c in cands) / len(cands)
        reasons = {}
        for c in cands:
            reasons.update(c.reasons)
        sl = price * (0.99 if side == "long" else 1.01)
        tp = price * (1.01 if side == "long" else 0.99)
        return Signal(symbol=cands[-1].symbol, side=side, entry=price, sl=sl, tp=tp, confidence=score, tf=cands[-1].tf, reasons=reasons)
