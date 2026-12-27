#!/usr/bin/env python3
"""Write the entry's single office-microwave rule to /output/entry.txt."""

import os
from pathlib import Path


RULE = "With love, wipe your splatter: the next person's noodles did not order your curry as seasoning."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate_rule(rule: str) -> None:
    """Enforce the entry contract before creating or writing any output file."""
    assert 1 <= len(rule) <= 160, "rule must be 1-160 characters"
    assert "\n" not in rule and "\r" not in rule, "rule must be a single line"


def resolve_output_path() -> Path:
    """Resolve the destination at run time so callers can redirect output."""
    return Path(os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT_PATH))


def write_entry(rule: str, output_path: Path) -> None:
    validate_rule(rule)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rule, encoding="utf-8")


def main() -> None:
    write_entry(RULE, resolve_output_path())


if __name__ == "__main__":
    main()
