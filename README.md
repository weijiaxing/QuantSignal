# quant-signal-system（全中文脚手架 v2.5-zh）

专注：高质量交易信号生成（执行与回测仅提供脚手架，不会真实下单/跑回测）。以简洁清晰为目标，提供一条从“指标与策略 → 信号融合 → 质量门 → 日志/推送”的演示流水线。

## 特性
- 指标注册与运行：内置 `MA`、`VWAP` 示例，可扩展
- 策略插件：示例 `QQQBreakoutStrategy`（ORB + VWAP + ATR）
- 融合引擎：多数派方向 + 平均得分，演示性 SL/TP 计算
- 质量门：基于置信度与风险回报（RR）过滤，中文原因
- 日志：按日期/市场/标的分层 JSONL，附当日 manifest 索引
- 执行路由：禁用态占位（不会真实下单）
- 回测引擎：禁用态占位（不会真实回测）
- 配置：YAML 分层 + 参数解析器（按市场/类型/分级/会话/事件叠加）
- 测试：单元 + 集成测试，快速校验骨架的正确性

## 快速开始
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 启动 Worker（会写入按日期分层的 JSONL 信号日志）
python -m apps.worker.main

# 启动 API（含执行/回测脚手架接口，均返回 disabled）
uvicorn apps.api.main:app --reload
```
可选：切换日志根目录
```bash
export LOGS_BASE_DIR=/path/to/logs
python -m apps.worker.main
```

## 目录结构
- `apps/`：可执行应用（worker、api、backtest 引擎）
- `core/`：内核模块（配置、指标、融合、质量门、执行、存储）
- `plugins/`：策略与市场插件（例：QQQ 日内）
- `configs/`：YAML 配置
- `data/`：运行时输出（日志）
- `scripts/`：脚本（回放日志、快捷启动）
- `tests/`：单元/集成测试

## 流水线概览
1) 解析参数：`core.config.resolver.ParameterResolver`
2) 指标运行：`core.indicators.registry.IndicatorRegistry`
3) 策略候选：`plugins.markets.us.intraday.qqq_breakout.QQQBreakoutStrategy`
4) 融合生成：`core.orchestrator.fuse.FusionEngine`
5) 质量过滤：`core.quality.gate.QualityGate`
6) 输出记录：`core.storage.logging.SignalLogger`（JSONL）

## API（脚手架）
- 健康检查：`GET /health`
- 下单（禁用态）：`POST /exec/orders`
- 回测（禁用态）：`POST /backtest/run`
详见 `docs/exec.md` 与 `docs/backtest.md`。

## 配置与参数解析
- 配置文件位于 `configs/*.yaml`
- 参数解析会按层级叠加（默认 → 市场 → 类型 → 类型:分级 → 类型:符号 → 会话 → 事件）
- 示例：`QQQ`（ETF:QQQ）会覆盖 `orb_minutes=10`，`AAPL`（STOCK:Mega）为 `20`
详见 `docs/config.md`。

## 日志与回放
- JSONL 路径：`data/logs/signals/YYYY/MM/DD/<MARKET>/<SYMBOL>.jsonl`
- 当日索引：`_manifest.json`
- 回放脚本：
```bash
python scripts/replay_logs.py --date YYYY-MM-DD --market US --symbol QQQ
```
详见 `docs/logging.md` 与 `docs/signals.md`。

## 运行手册与排障
见 `docs/runbook.md`，涵盖环境准备、命令、常见问题（如绝对导入、Python 3.9 的 `Optional[T]` 注解）等。

## 测试
```bash
pytest -q
```
- 当前：6 个测试全部通过
- 范围：融合、解析器、QQQ 策略、日志、质量门、集成流水线
详见 `docs/tests.md`。

## 版本与兼容
- 运行时建议 Python 3.9+
- 若使用 3.9，请使用 `Optional[T]` 而非 `T | None`

