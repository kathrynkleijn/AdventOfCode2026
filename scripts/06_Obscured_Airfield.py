# Day 6: Obscured Airfield

import math
from collections import defaultdict, Counter

test_data = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

test_data_2 = """7-8,10
6-9,8
1-4,6
5-7,6,2,12
9-2,4,16
3-1,17
8-3,23
18-7,21,23
17-23
24-19,21
14-2,15,25
16-11,13
15-13,22
22-25
20-25,12,19
10-12,19,21
11-4
2-13
12-14"""

test_data_3 = """7-18,8,10
6-9,8
1-4,6
5-7,6,2,12
9-2,4,16
3-1,17
8-3,23
18-21,23
17-23
24-19,21
14-2,15,25
16-11,13
15-13,22
22-25
20-25,12,19
10-12,19,21
11-4
2-13
12-14"""


def number_of_lights(manual):
    lights = set()
    for line in manual:
        line_lights = line.split("-")
        lights.add(int(line_lights[0]))
        line_lights = line_lights[1].split(",")
        lights.update([int(light) for light in line_lights])
    if max(lights) != len(lights):
        print(max(lights), len(lights))
    return len(lights)


assert number_of_lights(test_data.split("\n")) == 9


def grid_size(maximum):
    return math.sqrt(maximum)


def centre_spot(grid_size):
    return math.floor(grid_size / 2)


def find_connections(manual):
    connections_dict = defaultdict(list)
    for line in manual:
        line_lights = line.split("-")
        first_light = line_lights[0]
        line_lights = line_lights[1].split(",")
        if not connections_dict[first_light]:
            connections_dict[first_light] = line_lights
        else:
            connections_dict[first_light].extend(line_lights)
        for light in line_lights:
            if not connections_dict[light]:
                connections_dict[light] = [first_light]
            else:
                connections_dict[light].append(first_light)
    return connections_dict


assert find_connections(test_data.split("\n")) == {
    "7": ["8", "5"],
    "8": ["7", "6", "3"],
    "6": ["9", "8", "1", "5"],
    "9": ["6", "2", "4"],
    "1": ["4", "6", "3"],
    "4": ["1", "9"],
    "5": ["7", "6", "2"],
    "2": ["5", "9"],
    "3": ["1", "8"],
}


def connection_length(number_of_steps, light, centre, connections_dict, visited):
    if number_of_steps > centre:
        # further than the centre, but could be a curving path
        return False
    if len(connections_dict[light]) == 3:
        # on the edge, check if it's the right number of steps
        return number_of_steps == centre

    # not at the edge. Log the step and search it's connections
    for connecting_light in connections_dict[light]:

        if connecting_light in visited:
            continue

        new_visited = visited.copy()
        new_visited.add(connecting_light)
        possible = connection_length(
            number_of_steps + 1, connecting_light, centre, connections_dict, new_visited
        )
        if possible:
            return True


def possible_centre(light, centre, connections_dict):
    # possible centre have 4 connections
    if len(connections_dict[light]) != 4:
        return None
    # possible centre has half a grid width of connections on all sides
    sides = 0
    for connecting_light in connections_dict[light]:
        possible_light = connection_length(
            1, connecting_light, centre, connections_dict, {light, connecting_light}
        )
        if possible_light:
            sides += 1

    if sides == 4:
        return True


def find_centre_point(manual):
    maximum = number_of_lights(manual)
    size = grid_size(maximum)
    centre = centre_spot(size)
    connections_dict = find_connections(manual)
    for light in connections_dict.keys():
        poss = possible_centre(light, centre, connections_dict)
        if poss is not None:
            return light


assert find_centre_point(test_data.split("\n")) == "6"
assert find_centre_point(test_data_2.split("\n")) == "5"
assert find_centre_point(test_data_3.split("\n")) == "5"

with open("../input_data/06_Obscured_Airfield.txt") as file:
    answer_manual = file.read().strip().split("\n")

answer_1 = find_centre_point(answer_manual)
print(answer_1)


# too low
