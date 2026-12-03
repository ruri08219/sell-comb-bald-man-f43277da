#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one sales line (at most 199 characters) to /output/entry.txt.
Standard library only.
"""

import hashlib
import os
import stat

LINE = (
    "Treadmill, $199, barely used \u2014 for the sloth at the zoo: "
    "ten minutes a day, and by March you will be the fastest "
    "sloth in the enclosure."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate is 1-199"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text, "entry must be a single line"
    data = text.encode("utf-8")
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)
    mode = stat.S_IMODE(os.stat(out_path).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt bytes do not match the chosen line"
    assert written.decode("utf-8") == text, "entry.txt is not valid UTF-8 text"
    print(f"wrote {len(text)} chars to {out_path}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
