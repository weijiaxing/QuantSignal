# 运行手册（Runbook）

## 环境准备
- Python 3.9+
- 建议使用虚拟环境（venv）

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## 启动 Worker（演示信号流水线）
```bash
python -m apps.worker.main
```
效果：
- 控制台输出中文提示（通过/过滤）
- 写入 `data/logs/signals/YYYY/MM/DD/<MARKET>/<SYMBOL>.jsonl`

可选：切换日志根目录
```bash
export LOGS_BASE_DIR=/path/to/logs
python -m apps.worker.main
```

## 启动 API（执行/回测脚手架）
```bash
uvicorn apps.api.main:app --reload
```
- 健康检查：`GET /health`
- 下单（禁用态）：`POST /exec/orders`
- 回测（禁用态）：`POST /backtest/run`

## 查看与回放日志
```bash
# 直接查看某天的 JSONL 文件是否生成
ls data/logs/signals/YYYY/MM/DD/US/

# 使用脚本汇总当天质量情况
python scripts/replay_logs.py --date YYYY-MM-DD --market US --symbol QQQ
```

## 常见问题排障
- 导入错误（相对导入越级）：统一使用绝对导入，例如 `from core.xxx import Yyy`
- Python 3.9 类型注解不支持 `A | None`：改为 `Optional[A]`
- 日志没有产生：
  - 确认 `apps.worker.main` 是否执行成功
  - 检查 `LOGS_BASE_DIR` 是否可写、路径正确
  - 确认 `configs/app.yaml` 中 `logs.base_dir` 默认值

## 测试
```bash
pytest -q
```
若失败，优先查看报错是否为导入/类型注解问题。
