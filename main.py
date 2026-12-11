"""Entry for make.fun "One Line: The Moon's Review of Earth".

Prints one line, at most 140 characters, in the voice of the Moon
reviewing Earth, and writes it to /output/entry.txt for the make.fun
program/v1 harness.
"""

import os

LINE = "3/5 stars: Beautiful blue marble, stunning oceans, but the tenants keep arguing over parking and setting the kitchen on fire."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: The Moon's Review of Earth
