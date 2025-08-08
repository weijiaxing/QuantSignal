# 回测脚手架：SimpleBarBacktestEngine（中文）

- 位置：`apps/backtest/engines/simple_bar_engine.py`
- 行为：返回禁用态占位响应（不会进行真实回测）
- 示例响应：
```json
{ "enabled": false, "status": "disabled", "message": "回测脚手架（未实现）" }
```
- API：`POST /backtest/run` 直接返回上述结构

要扩展：实现 `core.interfaces.base.IBacktestEngine.run` 并在 API 中替换引擎实例。
