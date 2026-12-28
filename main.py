"""Router hostage-negotiator one-liner for the Wi-Fi Drops at 99% bounty.

The router talked 99% of the download off the ledge; the last megabyte
is holding out for a helicopter, two pizzas, and an apology from an ex.
Collision check avoided the stock excuses (bills, microwave, sorry-tired,
need-a-break, premium last percent, buffering, other devices hogging).
Thirty-two candidates were drafted with the punchline on the last word;
this hostage-negotiator scene beat customs, wedding, exam, and bouncer
in pairwise comparison because its three sticky demands escalate to the
final-word twist.
"""

import os

LINE = (
    "I talked 99% of your download off the ledge; "
    "the last megabyte demands a helicopter, two pizzas, "
    "and a written apology from your ex."
)
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Enforce the brief: one line, at most 180 characters, router excuse."""
    assert line, "entry must not be empty"
    assert len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line, "entry must be a single line"
    assert "99%" in line, "excuse must name the 99 percent drop"
    assert line.endswith("ex."), "punchline must land on the last word"
    return line


def main():
    entry = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
