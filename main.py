"""Write the router one-liner entry to /output/entry.txt."""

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
