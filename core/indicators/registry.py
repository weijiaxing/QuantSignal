# -*- coding: utf-8 -*-
from typing import Dict, List
from .ma import MAIndicator
from .vwap import VWAPIndicator

class IndicatorRegistry:
    def __init__(self):
        self._reg = {
            "ma": MAIndicator(),
            "vwap": VWAPIndicator(),
        }

    def run_all(self, bars_by_tf: Dict[str, list], params: Dict) -> list:
        cands = []
        for name, ind in self._reg.items():
            cands += ind.run(bars_by_tf.get("1m", []), params)
        return cands
