#!/usr/bin/env python3
"""The office one-liner: moved meetings, striking Wi-Fi, lost passwords.

The meeting moved to 4:59 PM, the Wi-Fi unionized with the printer,
and the only person who knows the password is on leave — welcome to
the office, where the coffee is strong and the deadlines are stronger.
The line is written with pathlib's write_text, which takes the
encoding as an argument and writes the whole string at once. The gate
is 1-280 characters and is checked before anything is written.
Stdlib only.
"""

import os
from pathlib import Path

ONE_LINER = "The meeting has been moved to 4:59 PM, the Wi-Fi has unionized with the printer, and the only person who knows the password is on leave — welcome to the office, where the coffee is strong and the deadlines are stronger."
GATE_MIN, GATE_MAX = 1, 280
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = OUT_DIR / "entry.txt"


def main():
    line = ONE_LINER.strip()
    if "\n" in line or "\r" in line:
        raise SystemExit("one-liner must be a single line, no line breaks")
    if len(line) < GATE_MIN or len(line) > GATE_MAX:
        raise SystemExit("one-liner is %d chars, gate is %d-%d" % (len(line), GATE_MIN, GATE_MAX))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line, encoding="utf-8")
    print("office one-liner: %d chars -> %s" % (len(line), DEST))


if __name__ == "__main__":
    main()
