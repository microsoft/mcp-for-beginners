"""Compare a committed requirements lock with a fresh frozen uv export."""

import argparse
from pathlib import Path
import sys


def requirement_lines(text):
    return [line.strip() for line in text.splitlines()
            if line.strip() and not line.lstrip().startswith("#")]


def check(committed, exported):
    if not requirement_lines(exported):
        raise ValueError("The frozen requirements export is empty")
    if requirement_lines(committed) != requirement_lines(exported):
        raise ValueError(
            "requirements.lock differs from the frozen uv.lock export; "
            "regenerate and commit both lockfiles before merging")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("committed", type=Path)
    parser.add_argument("exported", type=Path)
    args = parser.parse_args()
    check(args.committed.read_text(encoding="utf-8"),
          args.exported.read_text(encoding="utf-8"))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"::error::{error}", file=sys.stderr)
        sys.exit(1)
