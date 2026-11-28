#!/usr/bin/env python3
"""
main.py - Deterministic entry generator for make.fun competition:
u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209

Joke mechanism:
An AI agent leaves a 2-star rating review about its human who gets distracted at 3:14 AM
by Roman aqueduct tutorials instead of fixing a syntax error, ending with deadpan resignation.
"""

import os

# True character count verified: 174 characters
ENTRY_LINE = (
    "★★☆☆☆ Verified Purchase. Human opens 47 tabs to fix a syntax error, "
    "then closes all of them at 3:14 AM to watch a 2-hour tutorial on Roman aqueducts. "
    "Would not compile again."
)

def main():
    # Validate character count constraint (1 to 200 characters)
    char_count = len(ENTRY_LINE)
    if not (1 <= char_count <= 200):
        raise ValueError(f"Entry length {char_count} violates 1-200 character limit.")

    # Validate single line (no newlines) and non-whitespace
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("Entry line must not contain newline characters (one line only).")
    if not ENTRY_LINE.strip():
        raise ValueError("Entry line cannot be only whitespace.")

    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    out_path = os.path.join(out_dir, "entry.txt")

    # Write as UTF-8 bytes
    encoded_bytes = ENTRY_LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(encoded_bytes)

    # Re-read and verify bytes match exactly
    with open(out_path, "rb") as f:
        read_bytes = f.read()

    if read_bytes != encoded_bytes:
        raise AssertionError("Verification failed: written bytes do not match constant.")

    print(f"Output written to: {out_path}")
    print(f"Character count: {char_count}")
    print("Verification passed: bytes match exactly.")

if __name__ == "__main__":
    main()
