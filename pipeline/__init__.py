"""Pipeline configuration and shared utilities."""

import os
import json
import yaml
from pathlib import Path

def load_config(config_path="configs/pipeline.yaml"):
    with open(config_path) as f:
        return yaml.safe_load(f)

def get_workspace_root():
    return Path(os.getcwd())

def ensure_dirs(workspace):
    for d in ['outputs/benchmark', 'outputs/dub', 'outputs/reports', 'outputs/references', 'outputs/clones', 'outputs/segments', 'outputs/diagnostics']:
        os.makedirs(os.path.join(workspace, d), exist_ok=True)

def save_json(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)
"
