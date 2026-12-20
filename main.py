# SPDX-License-Identifier: MIT
# Confirmed by bit on 2026-12-20; entry text unchanged.
# Packaged for submission under @lucky-lynx-kuku.
"""Write the one-line entry to /output/entry.txt (make.fun program/v1)."""
import os
import sys

ENTRY = "I can't come in: I coughed at 7:03 and my smartwatch asked if I'd crashed my car, then started calling an ambulance."


def main():
    if len(sys.argv) > 1:
        output = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        output = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        output = "/output/entry.txt"
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
