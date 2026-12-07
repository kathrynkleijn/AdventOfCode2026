# Day 4: Perilous Pier

from collections import Counter
import re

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


def build_instruction(code):
    # parse for all ?, no ?, single ?
    instruction = parse_barcode(code)
    if instruction is None:
        # find first not ?
        index = [num for num, val in enumerate(code) if val != "?"]
        if index:
            start_strip = index[0]
        code = "".join(col for col in code)
        # check if stripped barcode fits in one of the categories
        code = code.strip("?")
        instruction = parse_barcode(list(code), stripped=start_strip)
    if instruction is None:
        # multiple internal ?
        code_dict = {key: val for key, val in enumerate(code)}
        print(code_dict)
        colours = [col for col in code if col != "?"]

        pass

    return instruction


assert build_instruction(list("???")) == "r"
assert build_instruction(list("?rv")) == "vrv"
assert build_instruction(list("rgbrgbrgbr")) == "rgb"
assert build_instruction(list("??b?????")) == "b"
assert build_instruction(list("??rgbrgbr")) == "gbr"
assert build_instruction(list("??bg?v??")) == "bvbg"


print(build_instruction(list("o??v???y")))
