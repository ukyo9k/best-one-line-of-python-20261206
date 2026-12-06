"""Best One Line of Python -- make.fun entry.

Writes a single line of Python to entry.txt. That line, run on its own,
prints a Sierpinski triangle: a fractal drawn by one bitwise test.

The trick: an entry of Pascal's triangle is odd exactly when (k & n) == k
(Lucas's theorem), so the set of odd entries is the Sierpinski triangle.
One comparison, ``x&y==x``, decides every pixel -- ``&`` binds tighter
than ``==``, so it parses as ``(x & y) == x``.

Pure Python 3 standard library. No network, no input files.
Output is byte-identical across runs.
"""

import os

ONE_LINER = (
    "print('\\n'.join(''.join('#' if x&y==x else ' ' "
    "for x in range(32)) for y in range(32)))"
)


def main() -> None:
    if not 1 <= len(ONE_LINER) <= 500:
        raise SystemExit(
            f"one-liner must be 1-500 characters, got {len(ONE_LINER)}"
        )
    if not ONE_LINER.strip():
        raise SystemExit("one-liner must not be only whitespace")
    compile(ONE_LINER, "<entry>", "exec")  # must be valid Python as written

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
