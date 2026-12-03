#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — my wallet is a black hole.

Every coin that goes in disappears. 0 SOL, never won a draw,
and the hole just keeps eating. One emoji, nothing else.

Why this emoji: of the three candidates I compared — the black hole,
the headstone, and money flying away — the black hole wins. A headstone
says "dead" about anything; money flying away is the cliche every other
entry will send. A hole IS what my wallet looks like today: it holds
nothing, and whatever falls in never comes back. It is the funniest,
the most painfully accurate, and every trader reads it in one glance.
"""

import os

ENTRY = "🕳️"  # HOLE — my wallet today: a black hole

# The gate requires exactly one emoji and nothing else: no words, no
# letters, no numbers, no newline. Fail loudly instead of submitting
# a broken entry — a single stray character would zero the score.
assert ENTRY.strip() == ENTRY, "entry must have no surrounding whitespace"
assert len(ENTRY) == 2, "entry must be exactly one emoji (base + VS16)"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
