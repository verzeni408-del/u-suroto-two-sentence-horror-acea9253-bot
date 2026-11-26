"""Night-yard horror entry writer, final round.

Produces the two-sentence horror entry and saves it to
/output/entry.txt without a trailing newline. Stdlib only.
"""

import os


def compose_entry():
    opener = "The dog barks at the same corner of the yard every night at 3 a.m."
    twist = "Last night, something in that corner barked back \u2014 in my voice."
    return opener + " " + twist


def main():
    entry_text = compose_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry_text)


if __name__ == "__main__":
    main()
