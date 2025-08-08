# -*- coding: utf-8 -*-
from typing import List, Dict, Any
from ..interfaces.base import Bar, CandidateSignal, IIndicator

class VWAPIndicator(IIndicator):
    """示例占位：close>open 记为轻微多头"""
    def run(self, bars: List[Bar], params: Dict[str, Any]) -> List[CandidateSignal]:
        if not bars:
            return []
        last = bars[-1]
        bias = 10.0 if last.close > last.open else 0.0
        return [CandidateSignal(symbol=last.symbol, side="long" if bias>0 else "short", tf=last.tf, score=bias, reasons={"vwap_bias": bias})]
