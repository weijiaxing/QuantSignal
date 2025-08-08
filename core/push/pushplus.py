# -*- coding: utf-8 -*-
from typing import Dict, Optional
import os
from rich import print

class PushPlusNotifier:
    def __init__(self, token: Optional[str] = None):
        self.token = token or os.getenv("PUSHPLUS_TOKEN")

    def send(self, payload: Dict):
        print(f"[推送/PushPlus] 已生成推送负载：{payload}")
