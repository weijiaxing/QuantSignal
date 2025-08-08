# -*- coding: utf-8 -*-
"""接口定义（抽象基类）"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from dataclasses import dataclass

@dataclass
class Bar:
    ts: int
    open: float
    high: float
    low: float
    close: float
    volume: float
    tf: str
    symbol: str

@dataclass
class CandidateSignal:
    symbol: str
    side: str
    tf: str
    score: float
    reasons: Dict[str, float]

@dataclass
class Signal:
    symbol: str
    side: str
    entry: float
    sl: float
    tp: float
    confidence: float
    tf: str
    reasons: Dict[str, float]

class IDataProvider(ABC):
    @abstractmethod
    def subscribe(self, symbol: str, timeframe: str) -> None: ...
    @abstractmethod
    def fetch_klines(self, symbol: str, timeframe: str, limit: int=500) -> List[Bar]: ...

class IIndicator(ABC):
    @abstractmethod
    def run(self, bars: List[Bar], params: Dict[str, Any]) -> List[CandidateSignal]: ...

class INotifier(ABC):
    @abstractmethod
    def send(self, payload: Dict[str, Any]) -> None: ...

class IExecutor(ABC):
    @abstractmethod
    def place_order(self, intent: Dict[str, Any]) -> Dict[str, Any]: ...
    @abstractmethod
    def cancel_order(self, order_id: str) -> Dict[str, Any]: ...
    @abstractmethod
    def get_positions(self) -> List[Dict[str, Any]]: ...

class IBacktestEngine(ABC):
    @abstractmethod
    def run(self, signals: List[Dict[str, Any]], bars: List[Bar]) -> Dict[str, Any]: ...
