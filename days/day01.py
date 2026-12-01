from pathlib import Path

sample = """57
            57
            55
            57
            76
            78
            57
            45
            43
            78
            43
            76
            43
            78
            57
            45
            57
            76
            43
            43
            76"""


def parse(text: str) -> list[int]:
    return [int(line.strip()) for line in text.strip().splitlines()]


def count_ids(data: list[int]) -> dict[int, int]:
    counts = {}
    for i in data:
        counts[i] = counts.get(i, 0) + 1
    return counts


def ranked_ids(data: list[int], most: bool = True, n: int = 3) -> list[int]:
    counts = count_ids(data)
    return sorted(counts, key=counts.get, reverse=most)[:n]


def product(ids: list[int]) -> int:
    result = 1
    for i in ids:
        result *= i
    return result


def part1(data: list[int]) -> int:
    return product(ranked_ids(data, most=True))


def part2(data: list[int]) -> int:
    return product(ranked_ids(data, most=False))


if __name__ == "__main__":
    # Test on the sample first:
    print("Counts:", count_ids(parse(sample)))
    print("Sample part 1:", part1(parse(sample)), "(expected 186276)")
    print("Sample part 2:", part2(parse(sample)), "(expected 193050 by hand)")

    # Then the real input:
    input_path = Path(__file__).parent.parent / "inputs" / "day01.txt"
    data = parse(input_path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))