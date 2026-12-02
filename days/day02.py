from pathlib import Path

sample_1 = 'vrvbvg' # 
sample_2 = 'groovyyoyo' # 
sample_3 = 'roygbvroygbvroygbv' # 

waypoints_initial = '_oygbvr'
waypoints_r = '_oygbvr'
waypoints_o = '_ygbvro'
waypoints_y = '_gbvroy'
waypoints_g = '_bvroyg'
waypoints_b = '_vroygb'
waypoints_v = '_roygbv'

#break the string input into a list of individual letters 
def parse(text: str):
    list = []
    n = 2
    for i in range(len(text) - n + 1):
        list.append(tuple(text[i:i+n]))
    return list

#
def part1(data):
    list = []
    intial_point = data[0][0]
    list.append(waypoints_initial.find(intial_point))
    for i, p in data: 
        if i == "r":
            list.append(waypoints_r.find(p))
        elif i == "o":
            list.append(waypoints_o.find(p))
        elif i == "y":
            list.append(waypoints_y.find(p))
        elif i == "g":
            list.append(waypoints_g.find(p))
        elif i == "b":
            list.append(waypoints_b.find(p))
        else:
            list.append(waypoints_v.find(p))
    return list 
    


def part1_sum(data):
    return sum(data)


def part2(data):
    ...


if __name__ == "__main__":
    #test samples 
    for sample in (sample_1, sample_2, sample_3):
        parsed = parse(sample)
        distances = part1(parsed)
        total = part1_sum(distances)
        print(sample, "->", total)


    # # Then the real input:
    # input_path = Path(__file__).parent.parent / "inputs" / "day02.txt"
    # data = parse(input_path.read_text())
    # distances = part1(data)
    # print("Part 1:", distances)
    # print("Part 2:", part1_sum(distances))