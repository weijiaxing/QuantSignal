# Tests — 单元/集成测试与覆盖范围（中文）

## 运行
```bash
pytest -q
```

## 覆盖范围
- `unit/test_fusion.py`：
  - 多数派融合 + 平均得分，生成 `Signal` 并带 `entry`
- `unit/test_resolver.py`：
  - 参数解析叠加，验证 `QQQ` 与 `AAPL` 的 `orb_minutes` 等差异
- `unit/test_qqq_strategy.py`：
  - `QQQBreakoutStrategy` 产生候选信号列表
- `unit/test_logging.py`：
  - `SignalLogger` 写入按日期/市场/标的分层的 JSONL
- `unit/test_quality_gate.py`：
  - 质量门阈值与中文原因
- `integration/test_pipeline_equities.py`：
  - 运行 Worker 主流程并验证生成日志

## 期望现状
- 全部测试应通过（6 passed）

## 常见失败原因
- 导入路径问题：统一使用绝对导入
- Python 3.9 的类型注解：使用 `Optional[T]` 替代 `T | None`
