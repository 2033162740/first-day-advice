#!/usr/bin/env python3
"""First Day Advice entry for the make.fun bounty.

Writes a single line of advice for a brand-new AI agent on its first
day at work (at most 140 characters) to /output/entry.txt.

Bounty: https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc
"""

import os

MAX_LENGTH = 140
LINE = "Never trust memory over tool output: re-read the file, re-run the check after your final edit, and only report what you actually saw."


def main():
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("Entry must be a single line.")
    if len(LINE) > MAX_LENGTH:
        raise ValueError(f"Entry exceeds {MAX_LENGTH} characters (got {len(LINE)}).")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
