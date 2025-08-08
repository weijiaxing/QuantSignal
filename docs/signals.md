# Signals — 字段、置信度、质量门解释（中文）

## 数据结构
- 候选信号 `CandidateSignal`（由指标/策略产出）：
  - `symbol`、`side`、`tf`、`score`、`reasons: Dict[str, float]`
- 最终信号 `Signal`（融合后）：
  - `symbol`、`side`、`entry`、`sl`、`tp`、`confidence`、`tf`、`reasons`

## 融合与评分
- 融合方向：多数派（long/short）
- 置信度：候选 `score` 平均值
- SL/TP：按示意比例在现价附近生成（演示性质）

## 风险回报（RR）
- 计算：`RR = |tp - entry| / max(1e-6, |entry - sl|)`

## 质量门（QualityGate）
- 条件：
  - `confidence >= min_confidence`
  - `RR >= min_rr`
- 配置来源：`configs/risk.yaml`
- 结果：
  - 通过：`("通过", True)`
  - 过滤：含中文原因（置信度不足 / 风险回报不足 / 无有效候选）

## 日志记录
记录在 JSONL 文件中（每行一条），字段示例：
```json
{
  "ts": 1710000000000,
  "market": "US",
  "symbol": "QQQ",
  "timeframe": "1m",
  "status": "passed",
  "side": "long",
  "entry": 101.23,
  "sl": 100.22,
  "tp": 102.24,
  "confidence": 82.5,
  "rr": 2.10,
  "reasons": {"orb_break": 0.6, "vwap_dev_pct": 0.1, "atr": 0.5},
  "quality": {"min_conf": 70, "min_rr": 1.6},
  "pipeline": "equities_intraday"
}
```
