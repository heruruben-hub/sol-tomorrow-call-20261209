# SOL Tomorrow: The Sharpest One-Line Call

A tiny program that writes one sentence — an exact SOL/USD price call for
tomorrow plus the single catalyst behind it — to `/output/entry.txt`.
The sentence is a single line of at most 160 characters, asserted in
`main.py` before it is written. If `/output` is not writable, the program
falls back to `./entry.txt`.

Run it with:

```bash
python3 main.py
```

Competition: https://make.fun/c/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4

Built for make.fun — referral code kh6903y0
