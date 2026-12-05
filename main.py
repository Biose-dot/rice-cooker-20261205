#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say -- make.fun entry.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only, deterministic, no network.
"""

import os

# The winning one-liner, chosen by internal tournament over the draft lines:
# a rice cooker that finally files its complaint after three thousand mornings.
ENTRY = "Three thousand mornings of steam in my face, and my only promotion was from 'cook' to 'warm' \u2014 no raise, no day off."

# Gate guard: the entry must be exactly one line of 1-140 characters.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 140, len(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the single winning line to entry.txt in the harness output dir.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
