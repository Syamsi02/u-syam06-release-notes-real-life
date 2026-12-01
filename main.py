#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes a single changelog-style line about an everyday human habit
(the alarm that never really gets fixed) to /output/entry.txt.
Pure stdlib, deterministic: same input, same output, every run.
"""

import os


def build_entry() -> str:
    # 100 characters, one line, changelog format: version, fix, known issue.
    return (
        "v1.2.0 \u2014 Fixed: alarm now snoozes itself. "
        "Known issue: willpower still crashes every Monday morning."
    )


def main() -> None:
    entry = build_entry()
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
