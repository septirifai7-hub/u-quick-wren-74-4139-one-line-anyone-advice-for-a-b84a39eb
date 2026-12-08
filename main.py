"""Begin Again, Daily.

Craft: the line names the real obstacle -- pride demanding a grand
restart -- then replaces it with three small, doable proofs (a made
bed, a sent message, an honest hour). The closing turn reframes a new
life as evidence repeated daily, warm and actionable the same day.
Shortened from a longer draft to fit the 120-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "Start smaller than pride wants: one made bed, one sent message, "
    "one honest hour — proof you can begin again, daily."
)
MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
