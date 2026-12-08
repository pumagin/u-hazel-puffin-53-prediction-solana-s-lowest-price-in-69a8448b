"""Write the SOL 24h-low prediction entry to entry.txt.

The entry is a single fixed line: one exact predicted lowest SOL price
for the next 24 hours, plus a short reason anchored to live levels.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL's 24h low: $57.40 \u2014 today's $58.72 floor breaks overnight "
    "as the slide from $62.13 runs into the Fed decision."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path("out")
    path = Path(raw)
    if not path.is_absolute():
        # Relative paths resolve from the repository root (this file's dir).
        path = Path(__file__).resolve().parent / path
    return path


def main() -> None:
    # Guard the gate before writing: the entry must be 1-180 chars.
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        raise ValueError(f"entry length {len(ENTRY)} fails the 1-180 char gate")
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
