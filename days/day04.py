from pathlib import Path
import numpy as np



if __name__ == "__main__":
    # Test on the sample first:


    # Then the real input:
    input_path = Path(__file__).parent.parent / "inputs" / "day01.txt"
    data = parse(input_path.read_text())
 