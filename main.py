"""Write the pillow's midnight text to the output directory."""

import os

ENTRY = "Stop punching me into shape, then asking why I won't open up."
# The joke pairs fluffing a pillow by hand with the emotional
# complaint that it will not open up, so the last beat turns.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
