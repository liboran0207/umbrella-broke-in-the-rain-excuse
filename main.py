"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I folded mid-storm; the wind offered me a promotion to kite, "
    "and honestly I have waited my whole life to feel that important."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
