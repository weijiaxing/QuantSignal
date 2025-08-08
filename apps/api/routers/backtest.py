from fastapi import APIRouter
from pydantic import BaseModel
from apps.backtest.engines.simple_bar_engine import SimpleBarBacktestEngine

router = APIRouter(prefix="/backtest", tags=["backtest"])
engine = SimpleBarBacktestEngine(enabled=False)

class BacktestIn(BaseModel):
    strategy: str
    symbol: str
    from_ts: int
    to_ts: int

@router.post("/run")
def run_backtest(req: BacktestIn):
    return engine.run(signals=[], bars=[])
