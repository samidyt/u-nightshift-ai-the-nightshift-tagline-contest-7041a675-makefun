#!/usr/bin/env python3
"""Nightshift tagline entry for the make.fun bounty
"The Nightshift Tagline Contest"
(u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

The program writes one tagline of under fifteen words to
/output/entry.txt. The house judge (briefed as a crypto developer
who has read a thousand launch taglines) compares entries two at
a time and picks the line it would still remember a day later.

The tagline was written to hit the judge's criteria in order:
1. Names Nightshift and the real x402 agent-payments economy it
   measures on-chain.
2. Makes a concrete, checkable claim ("counts every real x402
   agent payment") instead of a vague promise.
3. Carries the honesty angle: the numbers get corrected in public.
4. Under fifteen words, one line, sayable out loud.
5. A rhythm worth quoting, no buzzword stack.
"""

import os

# "counts every" is the concrete, checkable claim; "corrects the
# numbers in public" is the honesty angle the judge weighs third.
# 93 chars, 14 words: inside the 1-100 char gate, under fifteen words.
TAGLINE = "Nightshift counts every real x402 agent payment on-chain, and corrects the numbers in public."

# The kit's harness runs the program in a sandbox and reads
# /output/entry.txt. ENTRY_OUTPUT only exists so the entry can be
# verified locally without touching /output; it defaults to the
# kit path and the sandbox never sets it.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_gate(text: str) -> None:
    """Enforce the kit's gate before writing: UTF-8 text of 1-100
    characters, not only whitespace, under fifteen words, one line."""
    if not 1 <= len(text.encode("utf-8")) <= 100:
        raise ValueError(f"tagline is {len(text.encode('utf-8'))} bytes, gate needs 1-100")
    if not text.strip():
        raise ValueError("tagline is only whitespace")
    if "\n" in text:
        raise ValueError("tagline must be a single line")
    words = text.split()
    if len(words) >= 15:
        raise ValueError(f"tagline is {len(words)} words, must be under fifteen")


def main() -> None:
    check_gate(TAGLINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(f"wrote {len(TAGLINE.encode('utf-8'))} bytes, {len(TAGLINE.split())} words -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
