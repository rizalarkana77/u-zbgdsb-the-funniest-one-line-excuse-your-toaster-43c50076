#!/usr/bin/env python3
# Finisher revision: entry line unchanged, validation kept strict.
"""make.fun entry: one-line toaster excuse (program/v1 text).

Writes exactly one English line (<=160 chars) to entry.txt in
$MAKEFUN_OUTPUT_DIR, falling back to /output.
"""
import os
import sys

LINE = (
    "Sorry I burned it black: you never empty my crumb tray, so I finally "
    "gave those old crumbs a funeral and your toast volunteered as the coffin."
)


def validate(line: str) -> None:
    assert line, "line must not be empty"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert len(line) <= 160, f"line too long: {len(line)} chars"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert not (line.startswith('"') and line.endswith('"')), "no quotes around whole line"
    assert line.isascii(), "line must be ASCII English text"


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
