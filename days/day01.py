from pathlib import Path 

sample =    """57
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

def part1(data: list[int]):
    return len(data)

def part2(data: list[int]):
    ...

if __name__ == "__main__":
    # Test on the sample first:
    print("Sample part 1:", part1(parse(sample)))
    print(parse(sample))

    # Then the real input:
    input_path = Path(__file__).parent.parent / "inputs" / "day01.txt"
    data = parse(input_path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))