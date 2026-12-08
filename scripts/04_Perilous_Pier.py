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


# def shortest_repeated(code):

#     if len(set(code)) == 1:
#         return code[0]
#     code = "".join(col for col in code)

#     for i in range(2, len(code) + 1):
#         substring = code[:i]
#         matches = re.findall(substring, code)
#         index = len(matches) * i
#         remaining_length = len(code) - index
#         if remaining_length < i:
#             remainder = code[index:]
#             if remainder == code[:remaining_length]:
#                 return substring


# def parse_barcode(code, stripped=None):
#     if set(code) == {"?"}:
#         return "r"
#     elif len(set(code) - {"?"}) == 1:
#         return list(set(code) - {"?"})[0]
#     elif not [key for key in Counter(code).keys() if key == "?"]:
#         if stripped is None:
#             return shortest_repeated(code)
#         elif len(set(code)) == 1:
#             return code[0]
#         else:
#             substring = shortest_repeated(code)
#             return substring[-stripped:] + substring[:-stripped]
#     elif Counter(code)["?"] == 1 and code[0] == "?":
#         code.remove("?")
#         return code[-1] + "".join(col for col in code[:-1])
#     elif Counter(code)["?"] == 1 and code[-1] == "?":
#         code.remove("?")
#         return "".join(col for col in code) + code[0]
#     elif Counter(code)["?"] == 1:
#         index = code.index("?")
#         code.remove("?")
#         instruction = (
#             "".join(col for col in code[:index])
#             + code[0]
#             + "".join(col for col in code[index:])
#         )
#         if stripped is None:
#             return instruction
#         else:
#             return instruction[-stripped:] + instruction[:-stripped]
#     else:
#         return None


# def smallest_factor(num):
#     for n in range(2, math.ceil(math.sqrt(num))):
#         if num % n == 0:
#             return n


def build_instruction(code):
    # # parse for all ?, no ?, single ?
    # instruction = parse_barcode(code)

    # if instruction is not None:
    #     return instruction

    # # find first not ?
    # index = [num for num, val in enumerate(code) if val != "?"]
    # if index:
    #     start_strip = index[0]
    # if start_strip == 0:
    #     start_strip = None
    # code = "".join(col for col in code)
    # # check if stripped barcode fits in one of the categories
    # test_code = code.strip("?")
    # instruction = parse_barcode(list(test_code), stripped=start_strip)

    # if instruction is not None:
    #     return instruction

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
            if set(code[:i]) == {"?"}:
                continue
            max_num_repeats = math.ceil(len(code) / i)
            possible_code = code[:i] * max_num_repeats
            passed = True
            for num, col in enumerate(code):
                if (
                    col != possible_code[num]
                    and col != "?"
                    and possible_code[num] != "?"
                ):
                    passed = False
                    break
            if passed:
                instruction = [col if col != "?" else "r" for col in code[:i]]
                return "".join(col for col in instruction)


def find_instruction_length(barcodes):
    count = 0
    for code in barcodes:
        # print(code, len(build_instruction(list(code))))
        count += len(build_instruction(list(code)))
    return count


# assert build_instruction(list("???")) == "r"
# assert len(build_instruction(list("?rv"))) == 2
# assert len(build_instruction(list("rgbrgbrgbr"))) == 3
# assert build_instruction(list("??b?????")) == "b"
# assert build_instruction(list("??b??bb??")) == "b"
# assert len(build_instruction(list("??rgbrgbr"))) == 3
# assert len(build_instruction(list("??bg?v??"))) == 4
# assert len(build_instruction(list("o??v"))) == 2
# assert len(build_instruction(list("o???v"))) == 3
# assert len(build_instruction(list("o??v???y"))) == 5

# assert find_instruction_length(test_data.strip().splitlines()) == 16

# assert len(build_instruction(list("????bgy"))) == 3
# assert len(build_instruction(list("??yg??o"))) == 5


with open("../input_data/04_Perilous_Pier.txt", "r") as file:
    barcodes = file.read().strip().splitlines()

answer_1 = find_instruction_length(barcodes)
print(answer_1)


# wrong
