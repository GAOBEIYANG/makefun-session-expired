#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice, made
as funny and as painful as possible.
"""
import os

LINE = (
    "Your session has expired. Please log in again \u2014 don't worry, "
    "your password is still exactly where you left it: nowhere you can "
    "remember, and the reset link is already in your spam folder."
)

def main() -> None:
    if len(LINE) > 199 or not LINE.strip():
        raise SystemExit(f"entry must be 1-199 non-blank chars, got {len(LINE)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
