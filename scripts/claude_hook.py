"""Syntax-check Python files edited through Claude Code."""
import ast
import json
from pathlib import Path
import sys
import tokenize


def main():
    event = json.load(sys.stdin)
    filename = event.get("tool_input", {}).get("file_path")
    if not filename:
        return 0
    path = Path(filename)
    root = Path(__file__).resolve().parents[1]
    if path.suffix != ".py" or not path.resolve().is_relative_to(root):
        return 0
    try:
        with tokenize.open(path) as source:
            ast.parse(source.read(), filename=str(path))
    except (SyntaxError, OSError) as error:
        print(f"Please repair {path.name}: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
