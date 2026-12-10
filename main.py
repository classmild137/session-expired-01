#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Bounty: u-azazex-your-session-has-expired-the-one-line-6bbcc24e

The program writes exactly one line to /output/entry.txt: the "your
session has expired, please log in again" notice, rewritten as funny
and as painful as possible.

The joke lands in three beats that get shorter: the flat official
notice, then a fake promise — log back in to see what we saved —
then the sting, which echoes the promise back as the denial:
"Spoiler: we saved nothing." The pain is the universal truth every
user knows: the session died and took the unsaved work with it, and
the system rubs it in with a spoiler warning. Comic timing first
(setup, fake hope, punch), originality second (no bare "please log
in again" boilerplate, no "turn it off and on again"), economy
third: 94 characters, no word wasted.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-180 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
The file holds exactly the 94-character line — no trailing newline.
"""

import os
import sys

LINE = "Your session has expired. Please log in again to see what we saved. Spoiler: we saved nothing."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 180 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry.
    assert 1 <= len(LINE) <= 180, "entry line outside 1-180 chars"
    assert "\n" not in LINE, "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"
    # Exactly three sentences: the notice, the fake promise, the sting.
    assert LINE.count(".") == 3, "entry must be three sentences"
    assert LINE.endswith("."), "entry must end with a period"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        # An empty MAKEFUN_OUTPUT_DIR is as useless as an unset one;
        # fall back to /output instead of writing into a bare filename.
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        path = os.path.join(out_dir, "entry.txt")
    os.umask(0o022)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the line: no trailing newline, mode 0644.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt round-trip mismatch"
    # Derive the length from LINE itself so this guard cannot drift
    # from the entry if the line is ever edited.
    assert len(written) == len(LINE), "entry.txt length mismatch"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
