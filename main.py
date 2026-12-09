"""Friday 5 PM Hotfix — the sharpest one-line commit message.

The premise is the worst hour in engineering: 5 p.m. on a Friday,
production login just broke on the deploy, and the weekend is about
to start. A good commit subject for that moment does two things in
as few hard words as possible — it says what broke and that it is
already fixed — because the tired engineer scrolling the log needs
the facts, not a story. The line below does exactly that: prod auth
broke on the Friday deploy, and it was rolled back. The only joke
is the hour itself: the rollback happened before the weekend
noticed, as if the weekend were a manager who must never find out.
No ticket number, no exclamation mark, no explanation — just the
fix, phrased so it could sit in a real shared history without
embarrassment. The semicolon does the work of a second sentence
while keeping the subject to one line, and the conventional
"fix:" prefix marks it as a repair rather than a feature. The message lives in ENTRY and is written out by
write_entry().
"""
import os

ENTRY = (
    "fix: prod auth broke on the Friday deploy; "
    "rolled back before the weekend noticed"
)

MIN_LENGTH = 1
MAX_LENGTH = 100
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Validate the commit subject against the gate, then write it out."""
    if not (MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH):
        raise ValueError(
            f"entry is {len(ENTRY)} characters; "
            f"the gate requires {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    write_entry()
