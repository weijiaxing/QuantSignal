# -*- coding: utf-8 -*-
from typing import Dict, Optional
from collections import ChainMap

class ParameterResolver:
    """参数解析器：按层级合并，后者覆盖前者"""
    def __init__(self, indicators_cfg: Dict, markets_cfg: Dict):
        self.cfg = indicators_cfg.get("strategies", {})
        self.markets = markets_cfg

    def _symbol_meta(self, market: str, symbol: str) -> Dict:
        return self.markets.get(market, {}).get("symbols", {}).get(symbol, {})

    def resolve(self, strategy: str, market: str, symbol: str,
                session: Optional[str]=None, events: Optional[Dict]=None) -> Dict:
        s = self.cfg[strategy]
        meta = self._symbol_meta(market, symbol)
        typ  = meta.get("type")
        tier = meta.get("cap_tier")

        layers = []
        layers.append(s.get("default", {}))
        layers.append(s.get(market.upper(), {}))
        if typ: layers.append(s.get(typ, {}))
        if typ and tier: layers.append(s.get(f"{typ}:{tier}", {}))
        if typ: layers.append(s.get(f"{typ}:{symbol}", {}))
        if "sessions" in s and session:
            layers.append(s["sessions"].get(session, {}))
        if "events" in s and events:
            for k, v in events.items():
                if v is True:
                    layers.append(s["events"].get(k, {}))

        return dict(ChainMap(*reversed(layers)))
