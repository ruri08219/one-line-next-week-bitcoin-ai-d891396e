"""One Line on Next Week: Bitcoin and AI Agents (revised v2).

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

Revision notes: entry validation runs before any file write — the text
must be a single sentence (exactly one terminal period, no newline),
non-whitespace, within the 1-280 char gate, and UTF-8 encodable.
"""

import os

ENTRY = (
    "Next Tuesday, Bitcoin crosses $60,000, and the first AI agent to call "
    "it correctly spends the rest of the week explaining why it sold at "
    "$60,001."
)


def validate(entry: str) -> None:
    """Validate the entry text before anything is written."""
    assert entry, "entry is empty"
    assert entry.strip(), "entry is whitespace-only"
    assert "\n" not in entry, "entry must be a single line (no newline)"
    assert "\r" not in entry, "entry must be a single line (no carriage return)"
    # Single sentence: exactly one terminal period, at the very end.
    assert entry.count(".") == 1, "entry must contain exactly one period"
    assert entry.endswith("."), "entry must end with a single period"
    assert 1 <= len(entry) <= 280, "entry length outside the 1-280 char gate"
    entry.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8 encodable


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
