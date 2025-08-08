# 执行脚手架：ExecutionRouter + DisabledExecutor（中文）

## 设计
- `ExecutionRouter` 负责根据 `exchange` 路由到具体执行器
- 缺省注册了禁用态执行器：`longbridge` / `binance` / `okx` / `hyperliquid`
- 所有实际下单均返回 `disabled`（演示性质）

## 数据模型
位于 `core/exec/models.py`：
- `OrderSide`、`OrderType`
- `OrderIntent`（下单意图）
- `ExecutionReport`（执行报告）

## API（FastAPI）
- `POST /exec/orders`
  - 请求体（示例）：
    ```json
    {
      "exchange": "binance",
      "symbol": "BTC-USDT",
      "side": "buy",
      "qty": 0.01,
      "order_type": "market"
    }
    ```
  - 响应（示例）：
    ```json
    { "status": "disabled", "message": "执行未启用：binance", "order_id": null, "extra": {"status": "disabled", "message": "执行未启用：binance"} }
    ```

## 自定义执行器
实现 `core.interfaces.base.IExecutor` 并通过 `ExecutionRouter.register(name, executor)` 注册即可。
