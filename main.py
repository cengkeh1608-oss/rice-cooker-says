"""Entry for make.fun bounty: What Your Rice Cooker Has Been Waiting to Say.

Writes the entry line to entry.txt in the output directory.
"""

ENTRY = (
    "You eat the crispy bottom layer in secret and tell people you throw "
    "it away. I burn it exactly how you like. On purpose. Every time."
)


def main():
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
