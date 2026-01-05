import yaml
from pathlib import Path

def load_config(path: str) -> dict:
    config_path = Path(path)

    if not config_path.exists():
        raise FileNotFoundError(f"Config File not found: {path}")
    
    with open(config_path, "r") as file:
        return yaml.safe_load(file)