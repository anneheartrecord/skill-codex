"""配置加载模块"""

import os
import yaml


DEFAULT_CONFIG = {
    "search": {
        "xcrawl_api_key": "",
        "request_delay": 1,
        "max_results_per_source": 5,
    },
    "output": {
        "format": "markdown",
        "default_dir": "./reports",
    },
}


def load_config(config_path: str = None) -> dict:
    """加载配置文件，如果不存在则使用默认配置。

    优先级：指定路径 > 当前目录 config.yaml > 默认配置
    """
    if config_path and os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            user_config = yaml.safe_load(f) or {}
        return _merge_config(DEFAULT_CONFIG, user_config)

    local_config = os.path.join(os.getcwd(), "config.yaml")
    if os.path.exists(local_config):
        with open(local_config, "r", encoding="utf-8") as f:
            user_config = yaml.safe_load(f) or {}
        return _merge_config(DEFAULT_CONFIG, user_config)

    return DEFAULT_CONFIG.copy()


def _merge_config(default: dict, override: dict) -> dict:
    """递归合并配置，override 覆盖 default。"""
    merged = default.copy()
    for key, value in override.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
            merged[key] = _merge_config(merged[key], value)
        else:
            merged[key] = value
    return merged
