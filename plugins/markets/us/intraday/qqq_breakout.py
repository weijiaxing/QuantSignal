# -*- coding: utf-8 -*-
"""QQQ 日内策略：ORB + VWAP + ATR（候选信号输出）"""
from typing import List, Dict, Any
from core.interfaces.base import Bar, CandidateSignal

class QQQBreakoutStrategy:
    def __init__(self, atr_period: int = 14):
        self.atr_period = atr_period

    @staticmethod
    def _tp(b: Bar) -> float:
        return (b.high + b.low + b.close) / 3.0

    def _vwap(self, bars: List[Bar]) -> float:
        numer = 0.0; denom = 0.0
        for b in bars:
            numer += self._tp(b) * max(b.volume, 0.0)
            denom += max(b.volume, 0.0)
        return numer/denom if denom>0 else bars[-1].close

    def _atr(self, bars: List[Bar]) -> float:
        if len(bars) < self.atr_period + 1:
            return 0.0
        trs = []
        for i in range(1, len(bars)):
            h, l, c1 = bars[i].high, bars[i].low, bars[i-1].close
            trs.append(max(h - l, abs(h - c1), abs(l - c1)))
        n = min(self.atr_period, len(trs))
        return sum(trs[-n:]) / float(n)

    def run(self, bars: List[Bar], params: Dict[str, Any]) -> List[CandidateSignal]:
        if not bars:
            return []
        tf = bars[-1].tf; symbol = bars[-1].symbol
        orb_n = int(params.get("orb_minutes", 15))
        vwap_band_pct = float(params.get("vwap_band_pct", 0.3))

        if len(bars) <= orb_n:
            return []

        orb_slice = bars[:orb_n]
        orb_high = max(b.high for b in orb_slice)
        orb_low  = min(b.low for b in orb_slice)
        last = bars[-1]; price = last.close
        vwap = self._vwap(bars)
        atr = self._atr(bars)
        if atr <= 0: return []

        dev = abs(price - vwap)/max(1e-9, vwap)*100.0
        within = dev <= vwap_band_pct
        out: List[CandidateSignal] = []

        if price > orb_high and within:
            mag = (price-orb_high)/max(1e-9, orb_high)*100.0
            score = min(100.0, 50.0 + mag*5.0 + max(0.0, (vwap_band_pct - dev))*10.0)
            out.append(CandidateSignal(symbol=symbol, side="long", tf=tf, score=score, reasons={"orb_break":mag,"vwap_dev_pct":dev,"atr":atr}))

        if price < orb_low and within:
            mag = (orb_low-price)/max(1e-9, orb_low)*100.0
            score = min(100.0, 50.0 + mag*5.0 + max(0.0, (vwap_band_pct - dev))*10.0)
            out.append(CandidateSignal(symbol=symbol, side="short", tf=tf, score=score, reasons={"orb_break":mag,"vwap_dev_pct":dev,"atr":atr}))

        return out
