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


def number_of_lights(manual):
    lights = set()
    for line in manual:
        line_lights = line.split("-")
        lights.add(int(line_lights[0]))
        line_lights = line_lights[1].split(",")
        lights.update([int(light) for light in line_lights])
    return max(lights)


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


def connection_length(number_of_steps, light, centre, connections_dict):
    for connecting_light in connections_dict[light]:
        print(connecting_light, connections_dict[connecting_light], number_of_steps)
        if len(connections_dict[connecting_light]) == 3:
            # connection is the edge
            if number_of_steps == centre:
                return True
            else:  # this is not the centre, so stop checking
                return None
        else:
            # not at the edge. Log the step and search it's connections
            number_of_steps += 1
            new_connections = connections_dict.copy()
            new_connections[connecting_light] = [
                l for l in new_connections[connecting_light] if l != light
            ]
            possible = connection_length(
                number_of_steps, connecting_light, centre, new_connections
            )
            if possible:
                return True


def possible_centre(light, centre, connections_dict):
    # possible centre have 4 connections
    if len(connections_dict[light]) != 4:
        return None
    # possible centre has half a grid width of connections on all sides - check first side
    possible_light = connection_length(0, light, centre, connections_dict)
    # need to check other sides

    return possible_light


def find_centre_point(manual):
    maximum = number_of_lights(manual)
    size = grid_size(maximum)
    centre = centre_spot(size)
    connections_dict = find_connections(manual)
    # possible_lights = []
    for light in connections_dict.keys():
        print(f"{light=}")
        poss = possible_centre(light, centre, connections_dict)
        if poss is not None:
            # possible_lights.append(light)
            return light
    # if len(possible_lights) == 1:
    #    return possible_lights[0]


# assert find_centre_point(test_data.split("\n")) == "6"
print(find_centre_point(test_data_2.split("\n")))


# need to build a map of distance. Then find distance to corners.
