# -*- coding: utf-8 -*-
from fastapi import FastAPI
from .routers import execute as execute_router
from .routers import backtest as backtest_router

app = FastAPI(title="quant-signal-system API", description="高质量交易信号系统（脚手架）")

@app.get("/health")
def health():
    return {"status": "ok", "msg": "服务运行正常"}

app.include_router(execute_router.router)
app.include_router(backtest_router.router)
