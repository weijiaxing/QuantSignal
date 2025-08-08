# -*- coding: utf-8 -*-
from typing import List, Dict, Any
import numpy as np
from ..interfaces.base import Bar, CandidateSignal, IIndicator

class MAIndicator(IIndicator):
    """MA5 vs MA20 简化示例"""
    def run(self, bars: List[Bar], params: Dict[str, Any]) -> List[CandidateSignal]:
        if len(bars) < 30:
            return []
        closes = np.array([b.close for b in bars], dtype=float)
        ma20 = closes[-20:].mean()
        ma5 = closes[-5:].mean()
        side = "long" if ma5 > ma20 else "short"
        score = abs(ma5 - ma20) / max(1e-6, ma20) * 100
        last = bars[-1]
        return [CandidateSignal(symbol=last.symbol, side=side, tf=last.tf, score=score, reasons={"ma_slope": score})]
