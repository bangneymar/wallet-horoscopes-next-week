#!/usr/bin/env python3
"""Wallet horoscope for next week: write one line to /output/entry.txt."""

from pathlib import Path

SETUP = "Next week you approve unlimited spending for a dapp you met yesterday,"
PUNCHLINE = " and your wallet files for divorce."
LINE = SETUP + PUNCHLINE


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
