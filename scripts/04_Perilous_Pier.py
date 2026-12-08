# Day 4: Perilous Pier

from collections import Counter
import re
import math

test_data = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

test_data_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


def build_instruction(code):

    if set(code) == {"?"}:
        return "r"
    elif len(set(code) - {"?"}) == 1:
        return list(set(code) - {"?"})[0]
    else:

        colours = [col for col in code if col != "?"]

        code = "".join(col for col in code)
        if (
            "?" in code
            and len(colours) == len(set(colours))
            and "?" not in code.strip("?")
        ):
            return "r" * len(code.strip("?"))

        if "?" in code:
            next_col = [num for num, col in enumerate(code) if col != "?"]
            code = code[next_col[0] :]

        for i in range(len(set(colours)), len(code) + 1):
            instruction = ["?"] * i
            passed = True

            for num, col in enumerate(code):
                if col == "?":
                    continue

                index = num % i
                if instruction[index] == "?":
                    instruction[index] = col
                elif instruction[index] != col:
                    passed = False
                    break

            if passed:
                instruction = [col if col != "?" else "r" for col in code[:i]]
                return "".join(col for col in instruction)


def find_instruction_length(barcodes):
    count = 0
    for code in barcodes:
        count += len(build_instruction(list(code)))
    return count


assert build_instruction(list("???")) == "r"
assert len(build_instruction(list("?rv"))) == 2
assert len(build_instruction(list("rgbrgbrgbr"))) == 3
assert build_instruction(list("??b?????")) == "b"
assert build_instruction(list("??b??bb??")) == "b"
assert len(build_instruction(list("??rgbrgbr"))) == 3
assert len(build_instruction(list("??bg?v??"))) == 4
assert len(build_instruction(list("o??v"))) == 2
assert len(build_instruction(list("o???v"))) == 3
assert len(build_instruction(list("o??v???y"))) == 5

assert find_instruction_length(test_data.strip().splitlines()) == 16

assert len(build_instruction(list("????bgy"))) == 3
assert len(build_instruction(list("??yg??o"))) == 5

assert len(build_instruction(list("r?rrrg"))) == 4

with open("../input_data/04_Perilous_Pier.txt", "r") as file:
    barcodes = file.read().strip().splitlines()

answer_1 = find_instruction_length(barcodes)
print(answer_1)

# Part 2

assert (
    find_instruction_length(
        ["".join(line for line in test_data_2.strip().splitlines())]
    )
    == 16
)

answer_2 = find_instruction_length(["".join(code for code in barcodes)])
print(answer_2)
