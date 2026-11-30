#!/usr/bin/env python3
"""Write the entry: a one-sentence git commit message explaining why
production broke on Monday morning."""
import os

TEXT = "fix: the 3 a.m. pager went off because the database migration I ran Friday finished migrating, just 62 hours late and straight into Monday."
# One sentence, 139 chars, no trailing newline: the gate counts 1-200 chars
# and the judge reads the entry exactly as written.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
