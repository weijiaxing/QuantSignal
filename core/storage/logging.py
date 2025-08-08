# -*- coding: utf-8 -*-
import os, json, time
from typing import Dict

class JsonLineLogger:
    """JSONL 流式日志写入（按日期/市场/标的分层）"""
    def __init__(self, base_dir: str = "data/logs"):
        self.base_dir = base_dir

    def _ensure_dir(self, path: str):
        os.makedirs(path, exist_ok=True)

    def _manifest_path(self, y: int, m: int, d: int) -> str:
        return os.path.join(self.base_dir, "signals", f"{y:04d}", f"{m:02d}", f"{d:02d}", "_manifest.json")

    def append_line(self, y: int, m: int, d: int, market: str, symbol: str, payload: Dict):
        day_dir = os.path.join(self.base_dir, "signals", f"{y:04d}", f"{m:02d}", f"{d:02d}", market.upper())
        self._ensure_dir(day_dir)
        file_path = os.path.join(day_dir, f"{symbol}.jsonl")
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
        # 维护当日索引
        man_path = self._manifest_path(y, m, d)
        self._ensure_dir(os.path.dirname(man_path))
        manifest = {"date": f"{y:04d}-{m:02d}-{d:02d}", "symbols": {}}
        if os.path.exists(man_path):
            try:
                with open(man_path, "r", encoding="utf-8") as mf:
                    import json as _j
                    manifest = _j.load(mf)
            except Exception:
                pass
        key = f"{market.upper()}/{symbol}"
        manifest["symbols"][key] = manifest["symbols"].get(key, 0) + 1
        with open(man_path, "w", encoding="utf-8") as mf:
            json.dump(manifest, mf, ensure_ascii=False, indent=2)

class SignalLogger(JsonLineLogger):
    def log(self, market: str, symbol: str, record: Dict):
        ts = record.get("ts") or int(time.time() * 1000)
        t = time.gmtime(ts / 1000.0)
        y, m, d = t.tm_year, t.tm_mon, t.tm_mday
        self.append_line(y, m, d, market, symbol, record)
