# Server Configuration Manager (Python)

## Overview

A Python-based configuration management tool that validates and generates
server configurations using YAML files. Designed to simulate real-world
DevOps configuration workflows.

## Features

- YAML-based server definitions
- Schema and business-rule validation
- Port conflict detection
- Dry-run support for safe validation
- JSON config generation

## Why This Project

Modern DevOps treats infrastructure configuration as data.
This project demonstrates:

- Defensive programming
- Validation-first workflows
- Production-style Python structuring

## Usage

```bash
pip install -r requirements.txt

python src/main.py --config configs/prod.yaml --dry-run
python src/main.py --config configs/prod.yaml
```
## Output

After successful validation, the tool generates a final configuration file:
output/final_config.json

This file contains the validated and structured server configuration
ready for deployment or further automation.

Note: The `output/` directory is excluded from version control as it contains generated artifacts.
