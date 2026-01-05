import json
from pathlib import Path

def generator_output(config: dict, output_dir: str) -> Path:
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    output_path = Path(output_dir) / "final_config.json"

    with open(output_path, "w") as file:
        json.dump(config, file, indent=4)
    
    return output_path