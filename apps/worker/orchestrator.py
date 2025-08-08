# -*- coding: utf-8 -*-
"""实时流水线编排器（示例）：
- 读取配置 → 生成演示K线 → 运行指标与策略 → 融合 → 质量门 → 日志/控制台中文输出
"""
from core.config.loader import ConfigLoader
from core.config.resolver import ParameterResolver
from core.indicators.registry import IndicatorRegistry
from core.storage.stats import StatsService
from core.quality.gate import QualityGate
from core.orchestrator.fuse import FusionEngine
from core.interfaces.base import Bar
from core.storage.logging import SignalLogger
from plugins.markets.us.intraday.qqq_breakout import QQQBreakoutStrategy

class PipelineOrchestrator:
    def __init__(self):
        self.cfg = ConfigLoader()
        self.cfg_app = self.cfg.load_yaml("app.yaml")
        self.cfg_inds = self.cfg.load_yaml("indicators.yaml")
        self.cfg_mkts = self.cfg.load_yaml("markets.yaml")
        self.cfg_risk = self.cfg.load_yaml("risk.yaml")
        self.resolver = ParameterResolver(self.cfg_inds, self.cfg_mkts)
        self.stats = StatsService()
        self.registry = IndicatorRegistry()
        self.fusion = FusionEngine()
        self.qg = QualityGate(self.cfg_risk)
        import os
        base_dir = os.getenv('LOGS_BASE_DIR') or self.cfg_app.get('logs', {}).get('base_dir', 'data/logs')
        self.logger = SignalLogger(base_dir)
        self.qqq_strat = QQQBreakoutStrategy()

    def run_once(self, market: str, symbol: str):
        # 1) 解析参数（会为 QQQ 自动叠加 ETF:QQQ 的覆盖）
        params = self.resolver.resolve("equities_intraday", market, symbol, session="open")

        # 2) 生成演示K线（真实系统此处应接WS/TSDB）
        bars = [Bar(ts=i, open=100+i*0.1, high=100+i*0.2, low=100+i*0.05, close=100+i*0.15, volume=1000+i, tf="1m", symbol=symbol) for i in range(1, 60)]

        # 3) 指标运行
        cands = self.registry.run_all({"1m": bars}, params)

        # 4) QQQ 特定策略（ORB+VWAP+ATR）
        if symbol.upper() == 'QQQ':
            cands += self.qqq_strat.run(bars, params)

        # 5) 融合与质量门
        last_price = bars[-1].close
        sig = self.fusion.fuse(cands, last_price)
        ok, reason = self.qg.evaluate(sig)

        # 6) 记录日志 + 中文控制台输出
        rec = {
            'ts': bars[-1].ts,
            'market': market.upper(),
            'symbol': symbol,
            'timeframe': '1m',
            'status': 'passed' if ok else 'filtered',
            'side': getattr(sig, 'side', None) if sig else None,
            'entry': getattr(sig, 'entry', None) if sig else None,
            'sl': getattr(sig, 'sl', None) if sig else None,
            'tp': getattr(sig, 'tp', None) if sig else None,
            'confidence': getattr(sig, 'confidence', 0.0) if sig else 0.0,
            'rr': (abs(sig.tp - sig.entry) / max(1e-6, abs(sig.entry - sig.sl))) if sig else 0.0,
            'reasons': getattr(sig, 'reasons', {} ) if sig else {},
            'quality': {'min_conf': self.qg.min_conf, 'min_rr': self.qg.min_rr},
            'pipeline': 'equities_intraday',
        }
        self.logger.log(market, symbol, rec)
        if ok and sig:
            print(f"【通过】{symbol} | 方向: {'多' if sig.side=='long' else '空'} | 置信度: {sig.confidence:.2f} | 入场: {sig.entry:.2f} | 止损: {sig.sl:.2f} | 止盈: {sig.tp:.2f} | 因素: {list(sig.reasons.keys())}")
        else:
            print(f"【过滤】{symbol} | 原因: {reason}")

