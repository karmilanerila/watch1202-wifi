"""Write the router hostage-negotiator one-liner entry to /output/entry.txt.

The router talked 99% of the download off the ledge; the last megabyte
is holding out for a helicopter, two pizzas, and an apology from an ex.
"""

import os

LINE = "I talked 99% of your download off the ledge; the last megabyte demands a helicopter, two pizzas, and a written apology from your ex."


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
