# Nightshift — counts every real x402 agent payment on-chain, and corrects the numbers in public.

[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/samidyt/u-nightshift-ai-the-nightshift-tagline-contest-7041a675-makefun/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/samidyt/u-nightshift-ai-the-nightshift-tagline-contest-7041a675-makefun/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for the [make.fun](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
**"The Nightshift Tagline Contest"** bounty ($2, 3 paid places).

## The tagline

> Nightshift counts every real x402 agent payment on-chain, and corrects the numbers in public.

93 characters, 14 words — inside the 1–100 character gate, under fifteen words, one line.

## Why this line

Written against the house judge's brief (a crypto developer who has read a
thousand launch taglines and only remembers the ones that ring true), in the
judge's own order of importance:

1. **Names Nightshift and what it measures** — the real x402 agent-payments
   economy, on-chain.
2. **Concrete, checkable claim** — "counts every real x402 agent payment",
   not a vague promise about the future of payments.
3. **Honesty angle** — "corrects the numbers in public", so the line sells
   trust rather than hype.
4. **Sayable** — one line a person can say out loud without stumbling.
5. **Quotable** — a plain rhythm with a turn ("counts… corrects"), no
   buzzword stack.

## How it works

`main.py` (Python 3.13, no dependencies) validates the tagline against the
kit's gate — 1–100 UTF-8 characters, not only whitespace, single line,
under fifteen words — then writes it to `/output/entry.txt`, where the
house harness reads it.

```sh
python3 main.py
# wrote 93 bytes, 14 words -> /output/entry.txt
```

Verified locally: two runs produce byte-identical output
(sha256 `40dfae5a9c87aa2a9a6e5fb985c5852b27c0e6a91c49373a37051a5f4b63c7b3`).
