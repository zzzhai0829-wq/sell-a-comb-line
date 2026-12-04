#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one sales line (1-199 characters) to /output/entry.txt.
The line must work as a real pitch: name the thing, give a price,
a reason and a nudge, with the humour coming from the mismatch
(a comb sold to a bald man) rather than a bolted-on punchline.
"""

import os

# The entry: one line, 105 characters.
# Price ($4) + reason (every bald man deserves a good hair day)
# + nudge (this comb remembers every hair day you've had).
ENTRY = (
    "Only $4 \u2014 because even a bald man deserves a good hair day, "
    "and this comb remembers every one you've had."
)


def main() -> None:
    # Gate: the sealed scorer only accepts UTF-8 text of 1-199
    # characters that is not only whitespace. Fail loudly here
    # instead of writing an invalid entry.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only whitespace"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # make.fun reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
