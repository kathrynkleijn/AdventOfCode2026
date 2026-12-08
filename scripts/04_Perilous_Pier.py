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


def shortest_repeated(code):

    if len(set(code)) == 1:
        return code[0]
    code = "".join(col for col in code)

    for i in range(2, len(code)):
        substring = code[:i]
        matches = re.findall(substring, code)
        index = len(matches) * i
        remaining_length = len(code) - index
        if remaining_length < i:
            remainder = code[index:]
            if remainder == code[:remaining_length]:
                return substring


def parse_barcode(code, stripped=None):
    if set(code) == {"?"}:
        return "r"
    elif len(set(code) - {"?"}) == 1:
        return list(set(code) - {"?"})[0]
    elif not [key for key in Counter(code).keys() if key == "?"]:
        if stripped is None:
            return shortest_repeated(code)
        elif len(set(code)) == 1:
            return code[0]
        else:
            substring = shortest_repeated(code)
            return substring[-stripped:] + substring[:-stripped]
    elif Counter(code)["?"] == 1 and code[0] == "?":
        code.remove("?")
        return code[-1] + "".join(col for col in code)
    elif Counter(code)["?"] == 1 and code[-1] == "?":
        code.remove("?")
        return "".join(col for col in code) + code[0]
    elif Counter(code)["?"] == 1:
        index = code.index("?")
        code.remove("?")
        instruction = (
            "".join(col for col in code[:index])
            + code[0]
            + "".join(col for col in code[index:])
        )
        if stripped is None:
            return instruction
        else:
            return instruction[-stripped:] + instruction[:-stripped]
    else:
        return None


def smallest_factor(num):
    for n in range(2, math.ceil(math.sqrt(num))):
        if num % n == 0:
            return n


def build_instruction(code):
    # parse for all ?, no ?, single ?
    instruction = parse_barcode(code)

    if instruction is not None:
        return instruction

    # find first not ?
    index = [num for num, val in enumerate(code) if val != "?"]
    if index:
        start_strip = index[0]
    code = "".join(col for col in code)
    # check if stripped barcode fits in one of the categories
    code = code.strip("?")
    instruction = parse_barcode(list(code), stripped=start_strip)

    if instruction is not None:
        return instruction

    # multiple internal ?
    code_dict = {key: val for val, key in enumerate(code)}
    colours = [col for col in code if col != "?"]

    if len(colours) == 2:
        # only 2 colours
        if Counter(code)["?"] % 2 == 0:
            return colours[0] + colours[1]
        else:
            return colours[0] * (Counter(code)["?"] + 1) + colours[1]
    else:
        print(code_dict)
        print(colours)
        instruction = code
        for colour in colours:
            index = code_dict[colour]
            factor = smallest_factor(index)
            if factor is not None:
                for i in range(factor, index, factor):
                    if instruction[i] == "?":
                        instruction[i] = colour
        print(instruction)
        instruction = [col if col != "?" else "r" for col in instruction]
        print(instruction)


assert build_instruction(list("???")) == "r"
assert build_instruction(list("?rv")) == "vrv"
assert build_instruction(list("rgbrgbrgbr")) == "rgb"
assert build_instruction(list("??b?????")) == "b"
assert build_instruction(list("??b??bb??")) == "b"
assert build_instruction(list("??rgbrgbr")) == "gbr"
assert build_instruction(list("??bg?v??")) == "bvbg"
assert build_instruction(list("o??v")) == "ov"

# print(build_instruction(list("o???v")))

print(build_instruction(list("o??v???y")))
