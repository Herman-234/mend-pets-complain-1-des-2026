#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes one complaint line, in a dog's voice, to entry.txt.
Gate: 1-140 UTF-8 characters, one line, no trailing newline.
"""
import os

LINE = "My human posted my snoring, got 4 million views, and paid me zero bacon \u2014 I am the content and I don't even get royalties."


def pick_output_dir():
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write_probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return "."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    assert "\n" not in line
    out_dir = pick_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Validation guard: read the file back and prove it round-trips
    # byte-for-byte inside the 1-140 char gate before we claim success.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "entry.txt did not round-trip"
    assert written == written.strip(), "entry has stray whitespace"
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
