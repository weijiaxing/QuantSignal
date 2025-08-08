# Config — 分层参数与文件说明（中文）

## 配置文件一览
- `configs/app.yaml`：应用与日志基础配置
- `configs/indicators.yaml`：策略参数（含默认/市场/类型/分级/符号/会话/事件层级）
- `configs/markets.yaml`：市场与标的元数据（类型、分级等）
- `configs/risk.yaml`：质量门阈值等
- `configs/push.yaml`：推送配置（例如 PushPlus）

## 快速示例
`configs/indicators.yaml`（节选）：
```yaml
strategies:
  equities_intraday:
    default:
      timeframes: ["1m","5m","15m"]
      orb_minutes: 15
      vwap_band_pct: 0.40
      atr_k_stop: 1.5
      atr_k_take: 2.2
      vol_z_spike: 3.0
      opening_only: false

    US:
      vol_z_spike: 2.5

    ETF:
      vwap_band_pct: 0.30
      atr_k_stop: 1.2
      vol_z_spike: 2.0

    "ETF:QQQ":
      orb_minutes: 10
      opening_only: true
      vwap_band_pct: 0.28
      atr_k_stop: 1.15

    STOCK:
      vwap_band_pct: 0.50
      atr_k_stop: 1.6
      earnings_blackout: "1d"

    "STOCK:Mega":
      orb_minutes: 20
```
`configs/markets.yaml`：
```yaml
us:
  symbols:
    QQQ: { type: ETF, cap_tier: Mega }
    AAPL: { type: STOCK, cap_tier: Mega }
```
`configs/risk.yaml`：
```yaml
quality_gate:
  min_confidence: 70
  min_rr: 1.6
  cooldown_bars: 3
  max_spread_pct: 0.03
```

## 参数解析器（层级叠加）
由 `core.config.resolver.ParameterResolver` 完成，叠加顺序（后覆盖前）：
1. 默认：`default`
2. 市场：如 `US`
3. 类型：如 `ETF` / `STOCK`
4. 类型:分级：如 `STOCK:Mega`
5. 类型:符号：如 `ETF:QQQ`
6. 会话：`sessions.<name>`（若指定）
7. 事件：`events.<key>` 为 true 的项（若指定）

示例：
- `QQQ` 解析到 `orb_minutes=10`（来自 `ETF:QQQ`）
- `AAPL` 解析到 `orb_minutes=20`（来自 `STOCK:Mega`）
这两点由单元测试覆盖。

## 应用与日志
`configs/app.yaml`：
```yaml
app:
  name: quant-signal-system
  log_level: INFO
  worker:
    default_timeframes: ["1m","5m","15m"]
logs:
  base_dir: data/logs
  format: jsonl
```

## 推送
`configs/push.yaml`：
```yaml
push:
  pushplus:
    token: ${PUSHPLUS_TOKEN}
```
可通过环境变量注入。
