#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the 278-character repeatable formula to /output/entry.txt.
Hook lock (first 2s) + caption system + retention beat map + tool chain,
applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".
The gate allows 1 to 280 characters, so the entry asserts its own length.
"""
import os

ENTRY = "HOOK 0-2s: alarm 06:00, bal up; 'AI farmed while I slept?' - say 'I woke up richer.' CAPS word-by-word bold white, yellow=$/#, lower-3rd. BEATS 3-12 agent 2:00/3:30/5:00 1 line ea; 13-20 1 fail; 21-26 bal now; 27-30 'What breaks tomorrow?' TOOLS GPT-4o+11Labs+CapCut 9:16/30fps."

def main():
    assert 1 <= len(ENTRY) <= 280, "entry must fit the 1-280 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
