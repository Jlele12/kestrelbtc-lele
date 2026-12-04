#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes the contest's one line (<=240 chars) to /output/entry.txt: a witty
prediction about next week at the intersection of Bitcoin and AI agents.
No network, no randomness: every run writes the same text so both graded
runs match byte for byte.
"""

from pathlib import Path

LINE = (
    "Next week's Bitcoin call from every AI agent: 'to the moon, "
    "statistically.' Mine: the agents trade the halving countdown, the "
    "humans trade vibes, and both blame the other's data for the dump."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
