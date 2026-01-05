import argparse
from loader import load_config
from validator import validate_config, ValidationERROR
from generator import generator_output

def main():
    parser = argparse.ArgumentParser(
        description="Server Configuration Manager"
    )
    parser.add_argument("--config", required=True)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()

    try:
        config = load_config(args.config)
        validate_config(config)

        if args.dry_run:
            print("DRY RUN IS SUCCESSFUL. Configuration is valid")
        else:
            output = generator_output(config, "output")
            print(f"Configuration applied: {output}")
    except (ValidationERROR, Exception) as error:
        print(f"ERROR: {error}")


if __name__ == "__main__":
    main()