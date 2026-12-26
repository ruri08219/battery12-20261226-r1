"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line to /output/entry.txt: the battery's own excuse for
dying at 12 percent.
"""

import os

ENTRY = (
    "12% was my cover story — three years watching you screenshot "
    "chats you'll never send, and now I'm in witness protection."
)


def main() -> None:
    # Gate guard: UTF-8 text, 1-140 characters, exactly one line.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
