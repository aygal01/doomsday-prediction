#!/usr/bin/env python3
"""Doomsday prediction for make.fun: one line, one date, one reason."""

LINE = (
    "January 1, 2028: the world ends when the universe's free trial "
    "expires at midnight and nobody clicks renew."
)


def main():
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
