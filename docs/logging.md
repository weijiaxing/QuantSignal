# Logging — 交易信号日志（中文）

## 目录结构
- 路径：`data/logs/signals/YYYY/MM/DD/<MARKET>/<SYMBOL>.jsonl`
- 当日索引：`data/logs/signals/YYYY/MM/DD/_manifest.json`
  - 记录当日各符号的条数，便于统计

## 写入逻辑
由 `core.storage.logging.SignalLogger` 实现：
- 将记录写入对应 `jsonl` 文件（追加模式）
- 维护（创建/更新）当日 `_manifest.json`

## 示例 JSONL 记录
见 `docs/signals.md`。

## 回放与汇总
使用脚本：
```bash
python scripts/replay_logs.py --date YYYY-MM-DD --market US --symbol QQQ
```
输出包括：
- 当日记录数、通过率
- 通过样本的平均置信度/平均 RR
- Top 标的（当未指定 `--symbol`）
