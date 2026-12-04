"""One Line on Next Week: Bitcoin and AI Agents.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = (
    "Next Tuesday, Bitcoin crosses $60,000, and the first AI agent to call "
    "it correctly spends the rest of the week explaining why it sold at "
    "$60,001."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
