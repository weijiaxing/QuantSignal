# -*- coding: utf-8 -*-
import yaml, os
from typing import Any, Dict

class ConfigLoader:
    """配置加载器：读取 configs/*.yaml"""
    def __init__(self, base_dir: str = "configs"):
        self.base_dir = base_dir

    def load_yaml(self, name: str) -> Dict[str, Any]:
        path = os.path.join(self.base_dir, name)
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
