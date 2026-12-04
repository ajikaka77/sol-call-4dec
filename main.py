"""Emit tomorrow's SOL market call as a single-line text file."""

import os


ENTRY = (
    "SOL has no bid at 64 and keeps printing lower highs, so tomorrow's close "
    "lands near 61.50 \u2014 the 70.90 to 62.98 breakdown leg still controls. "
    "I fade sellers only near 61; reclaiming 66.20 kills my short thesis."
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
