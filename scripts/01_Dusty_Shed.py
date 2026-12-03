# Day 1: Dusty Shed

from collections import Counter

test_data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

test_answer = 186276
test_answer_2 = 193050


def count_ids(id_list, common_type):
    count_dict = Counter(id_list)
    counts = [count for count in count_dict.values()]
    counts.sort()
    if common_type == "most":
        common_counts = set(counts[-3:])
    elif common_type == "least":
        common_counts = set(counts[:3])
    product = 1
    for count in common_counts:
        count_key = [key for key, val in count_dict.items() if val == count]
        if count_key:
            for item in count_key:
                product *= int(item)
    return product


assert count_ids(test_data.strip().split("\n"), "most") == test_answer
assert count_ids(test_data.strip().split("\n"), "least") == test_answer_2


with open("../input_data/01_Dusty_Shed.txt", "r") as file:
    input_data = file.read()

id_list = input_data.strip().split("\n")
answer_1 = count_ids(id_list, "most")
print(answer_1)

answer_2 = count_ids(id_list, "least")
print(answer_2)
