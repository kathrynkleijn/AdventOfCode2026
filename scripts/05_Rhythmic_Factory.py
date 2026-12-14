# Day 5: Rhythmic Factory

import math
from itertools import product

test_data = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


class Display:

    def __init__(self, buttons=None, init=None, debug=False):
        self.out = init if init is not None else "0"
        self.buttons = buttons
        self.debug = debug

    def __str__(self):
        return self.out

    def append(self, num):
        self.out += str(num)
        return self.out.lstrip("0")

    def multiply(self, num):
        return str(int(self.out) * num)

    def divide(self, num):
        return str(math.floor(int(self.out) / num))

    def replace(self, num1, num2):
        return self.out.replace(num1, num2)

    def octal(self):
        num_repr = int(self.out)

        if num_repr < 8:
            return self.out
        next_digit = num_repr % 8
        updated = str(next_digit)

        remainder = num_repr - next_digit
        i = 1
        while remainder > 0:
            i += 1
            if num_repr - next_digit > 8**i:
                next_digit = ((num_repr - next_digit) % 8**i) / 8 ** (i - 1)
            else:
                next_digit = (num_repr - next_digit) / 8 ** (i - 1)
            updated += str(int(next_digit))
            remainder -= next_digit * 8 ** (i - 1)

        return updated[::-1]

    def backspace(self):
        return self.out[:-1] if len(self.out) > 1 else "0"

    def parse_button(self, button):
        button = button.lstrip("[").rstrip("]")
        if "*" in button:
            return self.multiply(int(button.replace("*", "")))
        if "/" in button:
            return self.divide(int(button.replace("/", "")))
        if "->" in button:
            num1 = button.split("->")[0]
            num2 = button.split("->")[1]
            return self.replace(num1, num2)
        if "oct" in button:
            return self.octal()
        if "bksp" in button:
            return self.backspace()
        return self.append(int(button))

    def possible_numbers(self, presses):
        nums = set()
        for seq in product(self.buttons, repeat=presses):
            if self.debug:
                print(seq)
            self.out = "0"
            for button in seq:
                self.out = self.parse_button(button)
            if self.debug:
                print(f"Display output is {self.out}")
            nums.add(self.out)

        return nums

    def sum(self, presses=3):
        nums = self.possible_numbers(presses)
        if self.debug:
            print(nums)
        nums.add("0")
        return sum([int(num) for num in nums])


instr1 = Display(init="123")
assert instr1.octal() == "173"
instr2 = Display(init="74")
assert instr2.octal() == "112"


test_microwave = Display(test_data.split())

assert test_microwave.sum() == 4268

with open("../input_data/05_Rhythmic_Factory.txt") as file:
    buttons = file.read().strip().split()

answer_microwave = Display(buttons)
answer_1 = answer_microwave.sum()
print(answer_1)
