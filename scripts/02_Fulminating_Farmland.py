# Day 2: Fulminating Farmland

test_input = "obbvb"
test_input_2 = "roygbv"
test_input_3 = "vbgyor"
test_input_4 = "vvvvvv"

waypoints = "roygbv"
distances_dict = {}

for num_a, waypoint_a in enumerate(waypoints):
    for num_b, waypoint_b in enumerate(waypoints):
        pair = waypoint_a + waypoint_b
        if num_b > num_a:
            distance = num_b - num_a
        elif num_b < num_a:
            distance = (6 - num_a) + num_b
        elif num_a == num_b:
            distance = 6
        distances_dict[pair] = distance


def check_distance(program):
    program_pairs = [
        waypoint_a + waypoint_b
        for waypoint_a, waypoint_b in zip(program[:-1], program[1:])
    ]
    program_pairs.append("r" + program[0])
    distance = 0
    for pair in program_pairs:
        distance += distances_dict[pair]
    return distance


assert [
    check_distance(test_input),
    check_distance(test_input_2),
    check_distance(test_input_3),
    check_distance(test_input_4),
] == [16, 11, 30, 35]

with open("../input_data/02_Fulminating_Farmland.txt", "r") as file:
    input_data = file.read()

answer_1 = check_distance(input_data.strip())
print(answer_1)
