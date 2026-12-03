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

    trees = set()
    for position in hash_positions:
        row = int(position[0])
        col = int(position[1])
        trees.add((row, col))

    return trees 

def squares(trees):
    count = 0

    for first in trees:
        for second in trees: 
            row1 = first[0]
            col1 = first[1]
            row2 = second[0]
            col2 = second[1]

            if row1 == row2 and col1 < col2: 
                side = col2 - col1 

                bottom_left = (row1 + side, col1) 
                bottom_right = (row2 + side, col2)

                if bottom_left in trees and bottom_right in trees:
                    count = count + 1 
    return count 


if __name__ == "__main__":
    #test samples 
    print(squares(space(parse(sample_1_sq))))   # expect 1
    print(squares(space(parse(sample_2_sq))))   # expect 2
    print(squares(space(parse(sample_30_sq))))  # expect 30

    # Then the real input:
    input_path = Path(__file__).parent.parent / "inputs" / "day03.txt"
    text = input_path.read_text()
    print()
    print(squares(space(parse(text))))
  