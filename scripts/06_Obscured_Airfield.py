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


def number_of_lights(manual):
    lights = set()
    for line in manual:
        line_lights = line.split("-")
        lights.add(int(line_lights[0]))
        line_lights = line_lights[0].split(",")
        lights.update([int(light) for light in line_lights])
    return max(lights)


assert number_of_lights(test_data.split("\n")) == 9


def grid_size(maximum):
    return math.sqrt(maximum)


def centre_spot(grid_size):
    return math.floor(grid_size)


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


def possible_centre(light, centre, connections_dict):
    # possible centre have 4 connections:
    if len(Counter(connections_dict)[light]) != 4:
        return None
    # possible centre has half a grid width of connections on all sides, but only need to check one side
    for connecting_light in connections_dict[light]:
        if connections_dict[connecting_light] == 3:
            # connection is the edge
            # if number of steps to connection == centre:
            #    return True
            # else: # this is not the centre, so stop checking
            #   continue
            pass

        else:  # what about turns? don't know
            # not at the edge. Log the step and search it's connections
            pass


def find_centre_point(manual):
    maximum = number_of_lights(manual)
    size = grid_size(maximum)
    centre = centre_spot(size)
    connections_dict = find_connections(manual)
    # possible_lights = []
    for light in connections_dict.keys():
        poss = possible_centre(light, centre, connections_dict)
        if poss is not None:
            # possible_lights.append(light)
            return light
    # if len(possible_lights) == 1:
    #    return possible_lights[0]


# assert find_centre_point(test_data.split("\n")) == "6"
