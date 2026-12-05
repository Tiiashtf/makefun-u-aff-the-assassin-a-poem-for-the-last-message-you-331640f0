#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes exactly one poem to /output/entry.txt: "Drafts" — about the
message typed at 2 a.m. and never sent, still living in the phone.

Deterministic: the same bytes on every run. No network, no input,
no randomness, no wall clock. Python 3 standard library only.
"""

import os

POEM = (
    "Drafts\n"
    "\n"
    "It is still there, in the small lit room\n"
    "of my phone \u2014 the message I typed at 2 a.m.\n"
    "and never sent.\n"
    "\n"
    "I wrote it the way you write a name\n"
    "on a fogged window, knowing the glass\n"
    "will clear by morning.\n"
    "\n"
    "I miss you. Three words, and the cursor\n"
    "blinking after them, a lighthouse\n"
    "that has forgotten the shore.\n"
    "\n"
    "I read it back. I read it back again,\n"
    "changed \u201cmiss\u201d to \u201cthink of,\u201d then back \u2014\n"
    "as if the right verb could make it safe.\n"
    "\n"
    "By dawn I had deleted every letter\n"
    "except the ones I never typed:\n"
    "the part where I said come back.\n"
    "\n"
    "It lives there still, unsent, unspoken \u2014\n"
    "a letter with no stamp, no address,\n"
    "only my thumbprint on the glass.\n"
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Never remove the output directory itself: it may be root-owned
    # inside a sticky parent. Create it if missing, clear only its
    # contents (best effort throughout — an unreadable or
    # non-writable directory must not kill the run), then write the
    # entry file.
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    try:
        names = os.listdir(OUTPUT_DIR)
    except OSError:
        names = []
    for name in names:
        path = os.path.join(OUTPUT_DIR, name)
        try:
            if os.path.isfile(path) or os.path.islink(path):
                os.remove(path)
        except OSError:
            pass
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
