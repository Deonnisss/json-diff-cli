import argparse
import json
import sys
from . import diff, load_json


def main():
    parser = argparse.ArgumentParser(description="Compare two JSON files.")
    parser.add_argument("before")
    parser.add_argument("after")
    args = parser.parse_args()
    try:
        changes = diff(load_json(args.before), load_json(args.after))
        print(json.dumps(changes, indent=2, ensure_ascii=True, allow_nan=False))
        return 1 if changes else 0
    except (OSError, ValueError, RecursionError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
