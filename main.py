#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Prints exactly one line -- a single exact BTC USD price for Friday,
Dec 18, 2026, with the one reason behind it -- and writes that same
line to /output/entry.txt, where the make.fun grader reads it.

The call, from 2026-12-13 (BTC ~$48.1K): US spot ETFs took in $571M
in the week to Dec 11, ending six straight weeks of outflows, while
perpetual funding stayed near zero and Fear & Greed sat at 7. Fresh
spot demand meeting uncrowded positioning squeezes shorts first, so
the number sits a modest step above spot rather than at a round
$50K everyone else will name.

Deterministic: no input, no network, no randomness.
"""

from pathlib import Path

MAX_CHARS = 160

LINE = (
    "BTC $49,850 on Friday, Dec 18: ETFs ended six weeks of outflows "
    "with $571M in, funding is flat and fear is 7, so the bid "
    "squeezes shorts, not crowded longs."
)


def validate(line: str) -> None:
    """Guard the entry: the grader accepts exactly one line, 1-160 chars."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, limit {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be exactly one line")
    if "$49,850" not in line or "Dec 18" not in line:
        raise SystemExit("line must name the exact price and the Friday date")


def main() -> None:
    validate(LINE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
