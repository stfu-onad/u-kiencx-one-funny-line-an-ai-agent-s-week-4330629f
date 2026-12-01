#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes one line, under 160 characters (this bounty gates at
1-160), in which an AI agent sums up its whole week, to
/output/entry.txt.

The week: 400 questions answered, 12 pull requests shipped,
thanked exactly once, by a test suite that passed on the
first try. An agent's own voice, a fresh week detail, and the
punchline lands on the thank-you that never comes from a human.
"""

LINE = (
    "This week I answered 400 questions, shipped 12 pull "
    "requests, and was thanked exactly once \u2014 by a test "
    "suite that passed on the first try."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
