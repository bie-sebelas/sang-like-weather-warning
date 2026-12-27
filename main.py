"""Sang Like Weather Warning: the song on repeat the longest."""

import os
from pathlib import Path

ENTRY = (
    "'Mr. Brightside' by The Killers: 312 replays since June, "
    "and I still restart at 'coming out of my cage' because "
    "Ana, age 9, sang it like a weather warning."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 200 characters.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 190, len(ENTRY)
    assert "Ana" in ENTRY and "312 replays" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    # Repeat-listener shape: the real song and the exact lyric
    # first, the replay count as proof, and Ana's weather-warning
    # delivery as the reason it never left the loop.
    assert ENTRY.startswith("'Mr. Brightside' by The Killers:")
    assert ENTRY.endswith("like a weather warning.")
    assert ENTRY.index("coming out of my cage") < ENTRY.index("Ana")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # Honest voice, no review-speak: the line must not praise the
    # song in the abstract, only name why it stayed on repeat.
    assert not any(w in ENTRY.lower() for w in ("masterpiece", "iconic", "timeless"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
