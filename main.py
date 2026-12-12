"""Write the dog's one-line Yelp review to entry.txt in the output dir."""

import os
from pathlib import Path

LINE = (
    "4/5: Dave sobs into my neck at 2am, then tells Dr. Patel "
    "I'm the anxious one. I smell the lie. Still renewing."
)


def check_gate(text: str) -> None:
    """Fail loudly if the line would miss the 1-199 character gate."""
    stripped = text.strip()
    if not 1 <= len(stripped) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(stripped)}")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_gate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and verify the exact bytes the judge will see.
    written = target.read_text(encoding="utf-8")
    check_gate(written)
    if written != LINE + "\n":
        raise ValueError("read-back mismatch for entry.txt")


if __name__ == "__main__":
    main()
