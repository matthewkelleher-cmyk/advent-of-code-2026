from pathlib import Path



# Then the real input:
input_path = Path(__file__).parent.parent / "inputs" / "day02.txt"
data = parse(input_path.read_text())
data_part_2 = input_path.read_text()