import sys
from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    """Turn raw puzzle text into a useful data structure."""
    lines = text.strip().splitlines()
    # TODO: convert lines into whatever shape the puzzle needs
    return lines


def part1(data):
    # TODO
    return None


def part2(data):
    # TODO
    return None


EXAMPLE = """\
paste the example from puzzle.md here
"""


def main():
    # Usage: python N.py        -> runs on the real input
    #        python N.py ex     -> runs on the example
    if len(sys.argv) > 1 and sys.argv[1] == "ex":
        text = EXAMPLE
    else:
        text = (HERE / "input").read_text()

    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
