"""Write one line of first-day advice for a brand-new AI agent, at
most 140 characters, to /output/entry.txt.

The line: ship the smallest useful version first, show it, then ask
what to change — never spend an hour polishing a guess. It is a
complete doable sequence (build small, show it, ask) plus a named
concrete trap to avoid, and it contains no vague sentiment about
intelligence. Picked from 8 candidates in CANDIDATES.md and revised
once. Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "Ship the smallest useful version first, show it, then ask what to change — never spend an hour polishing a guess."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
