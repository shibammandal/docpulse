import os
import yaml
from typing import Dict, Any

DEFAULT_CONFIG = {
    "project_name": "My Project",
    "description": "A project documented by DocPulse.",
    "source_dirs": ["src"],
    "docs_dir": "docs",
    "generators": {
        "readme": True,
        "api_docs": True,
        "architecture": True,
        "onboarding": False
    },
    "ignore_patterns": ["tests", "migrations", "node_modules", "venv", "__pycache__"]
}

def load_config(config_path: str = "docpulse.yaml") -> Dict[str, Any]:
    """Load configuration from YAML file or return defaults."""
    if not os.path.exists(config_path):
        return DEFAULT_CONFIG
    
    with open(config_path, "r", encoding="utf-8") as f:
        try:
            config = yaml.safe_load(f)
            # Merge with defaults
            merged = DEFAULT_CONFIG.copy()
            if config:
                for k, v in config.items():
                    if isinstance(v, dict) and k in merged and isinstance(merged[k], dict):
                        merged[k].update(v)
                    else:
                        merged[k] = v
            return merged
        except yaml.YAMLError as e:
            print(f"Error loading config {config_path}: {e}")
            return DEFAULT_CONFIG

def save_config(config: Dict[str, Any], config_path: str = "docpulse.yaml") -> bool:
    """Save configuration to YAML file."""
    try:
        with open(config_path, "w", encoding="utf-8") as f:
            yaml.dump(config, f, default_flow_style=False, sort_keys=False)
        return True
    except Exception as e:
        print(f"Error saving config {config_path}: {e}")
        return False
