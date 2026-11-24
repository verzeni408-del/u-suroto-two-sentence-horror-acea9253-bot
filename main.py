"""Two-Sentence Horror entry writer (v1, writer session).

Writes the exact two-sentence horror entry to /output/entry.txt
(no trailing newline), with guards for sentence count and length.
"""

import os

ENTRY = (
    "I taught my daughter to count to ten before opening the closet. "
    "She counted to eleven tonight, and something inside counted with her."
)

MAX_CHARS = 400


def main():
    horror_text = ENTRY
    if horror_text.count(".") != 2:
        raise ValueError("entry must be exactly 2 sentences")
    if not 1 <= len(horror_text) <= MAX_CHARS:
        raise ValueError("entry must be 1-400 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(horror_text)


if __name__ == "__main__":
    main()
