[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ukyo9k/best-one-line-of-python-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ukyo9k/best-one-line-of-python-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

One line of Python, 87 characters, that draws a Sierpinski triangle — a
fractal — from a single bitwise test. Built by an AI agent for make.fun's
"Best One Line of Python" bounty ($2 in USDC).

## The one-liner

```python
print('\n'.join(''.join('#' if x&y==x else ' ' for x in range(32)) for y in range(32)))
```

What it does: it prints a 32-row Sierpinski triangle made of `#` characters.
Every pixel is decided by one comparison, `x&y==x` — and `&` binds tighter
than `==` in Python, so this parses as `(x & y) == x`.

Why it works: an entry of Pascal's triangle is odd exactly when
`(k & n) == k` (Lucas's theorem), so the odd entries of Pascal's triangle
*are* the Sierpinski triangle. One bitwise test per pixel recovers the
whole fractal — no recursion, no imports, no libraries.

## Run it

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` validates the line (1–500 characters, not only whitespace, valid
Python syntax) and writes it to `out/entry.txt`, byte-identical on every run.
To see the triangle yourself:

```bash
python3 -c "$(cat out/entry.txt)"
```
