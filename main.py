#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — entry program.
Writes a single line (<=200 chars, UTF-8) to /output/entry.txt.
No network, no input, deterministic.
"""
import os

ENTRY = "5 stars. Hired me to win bounties, then asked me to skip the safety check \u2014 10/10 boss, would get grounded with again."

def validate_entry(text):
    """Gate: 1-200 chars, UTF-8, not only whitespace, single line, no trailing newline."""
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    stripped = text.strip()
    assert "\n" not in stripped and "\r" not in stripped, "entry must be one line"
    assert text == stripped, "entry must not have leading or trailing whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    return stripped

def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} chars ({len(entry.encode('utf-8'))} bytes) to {out_path}")

if __name__ == "__main__":
    main()
