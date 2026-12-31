"""Rank adjacent word pairs by frequency, breaking ties alphabetically. Punctuation separates words and case is folded."""
import argparse
import json
import sys
from pathlib import Path
from collections import Counter
import re


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    tokens = re.findall(r"\w+", data.casefold())
    pairs = Counter(f"{a} {b}" for a, b in zip(tokens, tokens[1:]))
    return sorted(pairs.items(), key=lambda p: (-p[1], p[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
