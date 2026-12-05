"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. No network, no input files, no dependencies.
"""

import os

LINE = (
    "By December 2027, Bitcoin crosses $250,000 and an AI agent — not a "
    "human — executes the first $1 billion corporate Bitcoin treasury buy."
)


def main() -> None:
    # Self-check against the gate: 1-180 characters, not only whitespace.
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "entry violates the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
