from plugins.markets.us.intraday.qqq_breakout import QQQBreakoutStrategy
from core.interfaces.base import Bar

def _bars(n=30, base=100.0, up=True):
    out = []
    for i in range(1, n+1):
        o = base + (i-1)*(0.1 if up else -0.1)
        h = o + 0.2
        l = o - 0.2
        c = o + (0.15 if up else -0.15)
        v = 1000 + i*10
        out.append(Bar(ts=i, open=o, high=h, low=l, close=c, volume=v, tf='1m', symbol='QQQ'))
    return out

def test_orb_vwap_atr_candidate():
    strat = QQQBreakoutStrategy(atr_period=5)
    bars = _bars(60, base=100.0, up=True)
    params = {"orb_minutes": 10, "vwap_band_pct": 0.5, "atr_k_stop": 1.15}
    cands = strat.run(bars, params)
    assert isinstance(cands, list)
