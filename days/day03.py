from pathlib import Path
import numpy as np

sample_1_sq = """#...#
.....
.....
.....
#...#"""

sample_2_sq = """#..#
.##.
.##.
#..#"""

sample_5_sq = """#.#.#
.....
#.#.#
.....
#.#."""

sample_30_sq = """#####
#####
#####
#####
#####"""

def parse(map):
    matrix = []
    for symbol in map.strip().splitlines(): 
        matrix.append(list(symbol))
    return matrix 

def space(matrix):
    grid = np.array(matrix)
    hash_positions = np.argwhere(grid == '#')
    return hash_positions

def is_equal(positions):
    ...

if __name__ == "__main__":
    #test samples 
    print('1 square: ', parse(sample_1_sq))
    print('hash position 1 square' , space(parse(sample_1_sq)))
    print('hash positions 20 squares ', space(parse(sample_30_sq)))

    # Then the real input:
    input_path = Path(__file__).parent.parent / "inputs" / "day02.txt"
    data = parse(input_path.read_text())
    data_part_2 = input_path.read_text()