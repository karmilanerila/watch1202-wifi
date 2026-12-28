# SPDX-License-Identifier: MIT
"""Router excuse one-liner entry."""
import os

LINE = "At 99% I saw the filename 'final_FINAL_v9', understood everything, and chose mercy."
assert len(LINE) <= 180 and "\n" not in LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.txt")
        with open(path, "wb") as f:
            f.write((LINE + "\n").encode())
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
