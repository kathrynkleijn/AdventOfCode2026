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
        display = self.out + str(num)
        return display.lstrip("0") if int(display) <= 9999 else self.out

    def multiply(self, num):
        display = int(self.out) * num
        return str(display) if display <= 9999 else self.out

    def divide(self, num):
        display = math.floor(int(self.out) / num)
        return str(display) if display <= 9999 else self.out

    def replace(self, num1, num2):
        display = self.out.replace(num1, num2)
        return display

    def octal(self):
        num_repr = int(self.out)

        if num_repr < 8:
            return self.out

        next_digit = num_repr % 8
        updated = str(next_digit)

        remainder = num_repr - next_digit
        i = 2
        exact = False
        while remainder > 0:
            if remainder > 8**i:
                next_digit = ((remainder) % 8**i) / 8 ** (i - 1)
            elif remainder == 8**i:
                next_digit = "01"
                exact = True
            else:
                next_digit = (remainder) / 8 ** (i - 1)
            if exact:
                updated += str(next_digit)
                remainder = 0
            else:
                updated += str(int(next_digit))
                remainder -= next_digit * 8 ** (i - 1)
            i += 1

        return updated[::-1] if int(updated[::-1]) <= 9999 else self.out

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

    def run_sequences(self, presses, nums):

        if presses == "inf":
            further_possibilities = True
            while further_possibilities:
                press_nums = set()
                for num in nums:
                    self.out = num
                    for button in self.buttons:
                        display = self.parse_button(button)
                        press_nums.add(display)
                if press_nums <= nums:
                    further_possibilities = False
                    break
                else:
                    nums.update(press_nums)

        else:
            for _ in range(presses):
                press_nums = set()
                for num in nums:
                    self.out = num
                    for button in self.buttons:
                        display = self.parse_button(button)
                        press_nums.add(display)
                if press_nums < nums:
                    break
                else:
                    nums.update(press_nums)

        return nums

    def possible_numbers(self, presses):
        nums = set("0")
        nums = self.run_sequences(presses, nums=nums)
        return nums

    def sum(self, presses=3):
        nums = self.possible_numbers(presses)
        if self.debug:
            print(nums)
        return sum([int(num) for num in nums])


instr1 = Display(init="123")
assert instr1.octal() == "173"
instr2 = Display(init="74")
assert instr2.octal() == "112"

instr3 = Display(init="4096")
assert instr3.octal() == "4096"


test_microwave = Display(test_data.split())

assert test_microwave.sum() == 4268

with open("../input_data/05_Rhythmic_Factory.txt") as file:
    buttons = file.read().strip().split()

answer_microwave = Display(buttons)
answer_1 = answer_microwave.sum()
print(answer_1)

assert test_microwave.sum(presses="inf") == 35332647

answer_2 = answer_microwave.sum(presses="inf")
print(answer_2)
