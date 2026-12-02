from pathlib import Path

sample_1 = 'roygbv' #expected travel distnace of 11 
sample_2 = 'vbgyor' # expected travel distance of 30 
sample_3 = 'vvvvvv' # expected travel distance of 35 


def parse(text: str):
    list = []
    for i in text:
        list.append(i)
    return list

def part1(data):
    ...

def part2(data):
    ...





if __name__ == "__main__":
    #test samples 
    print(parse(sample_1))

    # Then the real input:
    input_path = Path(__file__).parent.parent / "inputs" / "day01.txt"
    data = parse(input_path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))