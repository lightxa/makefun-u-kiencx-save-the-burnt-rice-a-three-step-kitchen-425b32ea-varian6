#!/usr/bin/env python3
"""Bread Slice Smoke Sponge: rescue scorched rice in three steps."""

from pathlib import Path

ENTRY = """1. Off heat: lay 1 white bread slice over rice, lid on 5 min; it sponges up smoke.
2. Lift bread out; scoop only pale top layer into warm bowl, never scrape bottom.
3. Fork-fluff 30 sec, fold in 1 tsp lemon zest; serve at once, no stirring in char."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    lines = ENTRY.splitlines()
    assert len(lines) == 3, len(lines)
    assert [line[:2] for line in lines] == ["1.", "2.", "3."]

    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
