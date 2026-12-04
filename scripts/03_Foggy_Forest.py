# Day 3: Foggy Forest

import itertools

test_data = [
    """#...#
.....
.....
.....
#...#""",
    """.#..#
.....
.....
.#..#
.....""",
    """.....
.....
.##..
.##..
.....""",
    """#.###
.##.#
##.##
.#.#.
.##.#""",
]

test_data_2 = [
    """#..#
.##.
.##.
#..#""",
    """#...#
.....
..#.#
.....
#.#.#""",
    """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
    """.##..
.##.#
.....
#.##.
..##.""",
]

test_data_3 = """#.#.#
.....
#.#.#
.....
#.#.#"""

test_data_4 = """#####
#####
#####
#####
#####"""


class ForestMap:

    def __init__(self, map, debug=False, prod=False):
        self.map = map
        self.rows = self.map.split("\n")
        self.grid = self.to_grid()
        self.m = len(self.rows)
        self.n = len(self.rows[0])
        self.size = (self.m, self.n)
        self.debug = debug
        self.prod = prod
        self.trees = self.find_trees()

    def __str__(self):
        return "\n".join(row for row in self.rows)

    def to_grid(self):
        return [list(row) for row in self.rows]

    def find_trees(self):
        trees = []
        for num, row in enumerate(self.rows):
            for point, position in enumerate(row):
                if position == "#":
                    trees.append((num, point))
        return trees

    def in_square(self, test_tree):
        row, col = test_tree
        remaining_rows = [tree for tree in self.trees if tree[0] >= row]
        trees_to_check = [tree for tree in remaining_rows if tree[1] >= col]
        trees_to_check.remove(test_tree)
        if self.debug:
            print(f"{test_tree=}")
            print(trees_to_check)
        if not trees_to_check:
            return 0
        # find other trees in row
        share_row = [tree[1] for tree in trees_to_check if tree[0] == row]
        if not share_row:
            return 0
        # find other trees in column
        share_col = [tree[0] for tree in trees_to_check if tree[1] == col]
        if not share_col:
            return 0
        # check if combined row/column exists
        corners = [tree for tree in itertools.product(share_col, share_row)]
        possible_rh_corner = [
            tree for tree in corners if tree[0] - test_tree[0] == tree[1] - test_tree[1]
        ]
        if self.debug:
            print("possible corners:")
            print(possible_rh_corner)
        corner_trees = [tree for tree in possible_rh_corner if tree in trees_to_check]
        if self.debug:
            print(f"{corner_trees=}")
        if corner_trees:
            return len(corner_trees)
        else:
            return 0

    def find_squares(self):
        if self.debug:
            print("aligned")
        count = 0
        for tree in self.trees:

            count += self.in_square(tree)
            if self.debug:
                print(count)
                print("\n")
        return count

    def distance_between(self, test_tree1, test_tree2):
        row1, col1 = test_tree1
        row2, col2 = test_tree2
        return abs(row1 - row2) + abs(col1 - col2)

    def in_rotated_square(self, test_tree):
        row, col = test_tree
        count = 0

        if self.debug:
            print(f"{test_tree=}")
        remaining_rows = [tree for tree in self.trees if tree[0] > row]

        if not remaining_rows:
            return 0

        trees_to_check = [tree for tree in remaining_rows if tree[1] > col]
        possible_lh_corner = [tree for tree in remaining_rows if tree[1] < col]
        if not trees_to_check:
            return 0
        if not possible_lh_corner:
            return 0

        if self.debug:
            print(remaining_rows, trees_to_check, possible_lh_corner)

        for tree in trees_to_check:
            distance = self.distance_between(tree, test_tree)
            for lh in possible_lh_corner:
                if self.debug:
                    print(
                        f"{tree}, {lh}, {distance=}, {self.distance_between(lh, test_tree)}"
                    )
                if distance == self.distance_between(lh, test_tree):
                    # lh corner exists
                    if self.debug:
                        print("LH corner exists")

                    possible_rh_corner = [
                        tree for tree in remaining_rows if tree[0] > lh[0]
                    ]
                    if not possible_rh_corner:
                        continue

                    if self.debug:
                        print("possible RH corner")
                    for rh in possible_rh_corner:
                        if self.debug:
                            print(f"{rh=}")
                            print(
                                self.distance_between(rh, lh),
                                self.distance_between(rh, tree),
                            )
                        if (
                            self.distance_between(rh, lh)
                            == self.distance_between(rh, tree)
                            and self.distance_between(rh, tree) == distance
                        ):
                            if rh[0] - test_tree[0] == tree[1] - lh[1]:
                                if self.debug:
                                    print("Square Found")
                                    print(test_tree, tree, lh, rh)

                                count += 1
            if self.debug:
                print(f"{count=}")
        return count

    def find_rotated_squares(self):
        if self.debug:
            print("rotated")
        count = 0
        for tree in self.trees:
            count += self.in_rotated_square(tree)
            if self.debug:
                print(count)
                print("\n")
        return count

    def find_all_squares(self):

        count = 0
        for tree in self.trees:
            if self.prod:
                print(f"Checking tree {tree}...")
            count += self.in_square(tree)
            count += self.in_rotated_square(tree)

        return count


for test in test_data:
    test_map = ForestMap(test)
    assert test_map.find_squares() == 1


for test in test_data_2:
    test_map = ForestMap(test)
    assert test_map.find_squares() == 2

test_map = ForestMap(test_data_3)
assert test_map.find_squares() == 5

test_map = ForestMap(test_data_4)
assert test_map.find_squares() == 30


with open("../input_data/03_Foggy_Forest.txt", "r") as file:
    input_data = file.read()


forest_map = ForestMap(input_data, prod=True)
answer_1 = forest_map.find_squares()
print(answer_1)


## Part 2

test_data_pt2 = [
    """#...#
.....
.....
.....
#...#""",
    """.#...
....#
.....
#....
...#.""",
    """..#..
.....
#...#
.....
..#..""",
    """....#..
.......
#......
.......
......#
.......
..#....""",
]

test_data_pt2_2 = [
    """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
]

test_data_pt2_3 = """#.###
.##.#
##.##
.#.#.
.##.#"""

test_data_pt2_4 = """#######
#######
#######
#######
#######
#######
#######"""

for test in test_data_pt2:
    test_map = ForestMap(test)
    assert test_map.find_all_squares() == 1

for test in test_data_pt2_2:
    test_map = ForestMap(test)
    assert test_map.find_all_squares() == 6


test_map = ForestMap(test_data_pt2_3)
assert test_map.find_all_squares() == 5

test_map = ForestMap(test_data_pt2_4)
assert test_map.find_all_squares() == 196


answer_2 = forest_map.find_all_squares()
print(answer_2)
