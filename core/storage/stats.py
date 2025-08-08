# -*- coding: utf-8 -*-
from typing import Dict

class StatsService:
    """滚动统计占位：返回简化的 ATR/点差/成交分位"""
    def profile(self, symbol: str) -> Dict:
        return {"atr": 1.0, "spread_pct": 0.01, "vol_percentile": 0.7}

    def pct_to_abs(self, price: float, pct: float) -> float:
        return price * pct / 100.0
