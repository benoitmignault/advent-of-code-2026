"""Advent of Code 2026 - Day XX
Run: python dayXX/solution.py
"""
from pathlib import Path

BASE_DIR = Path(__file__).parent


def read_input(filename: str) -> str:
    return (BASE_DIR / filename).read_text(encoding="utf-8").strip()


def parse(data: str):
    return data.splitlines()


def part1(lines) -> int:
    # TODO
    return 0


def part2(lines) -> int:
    # TODO
    return 0


def main():
    example = parse(read_input("example.txt"))
    print("Example - Part 1:", part1(example))
    # print("Example - Part 2:", part2(example))

    data = parse(read_input("input.txt"))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
