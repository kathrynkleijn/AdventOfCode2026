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
        return (
            (display.lstrip("0"), False) if int(display) <= 9999 else (self.out, True)
        )

    def multiply(self, num):
        display = int(self.out) * num
        return (str(display), False) if display <= 9999 else (self.out, True)

    def divide(self, num):
        display = math.floor(int(self.out) / num)
        return (str(display), False) if display <= 9999 else (self.out, True)

    def replace(self, num1, num2):
        display = self.out.replace(num1, num2)
        return (display, False)

    def octal(self):
        num_repr = int(self.out)

        if num_repr < 8:
            return (self.out, False)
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

        return (
            (updated[::-1], False) if int(updated[::-1]) <= 9999 else (self.out, True)
        )

    def backspace(self):
        return (self.out[:-1], False) if len(self.out) > 1 else ("0", False)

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

    def run_sequences(self, presses, nums, seq_dict):
        for seq in product(self.buttons, repeat=presses):
            if self.debug:
                print(seq)
            full_seq = seq

            unique = True
            for key, val in seq_dict.items():
                if seq[: len(key)] == key:
                    self.out = val
                    seq = seq[len(key) :]
                    unique = False
                    break
            if unique:
                self.out = "0"

            if len(set(seq)) == 1 and self.out == "0":
                button = list(set(seq))[0].lstrip("[").rstrip("]")
                if (
                    "*" in button
                    or "/" in button
                    or "bksp" in button
                    or "oct" in button
                ):
                    nums.add("0")
                    seq_dict[full_seq] = "0"
                elif "->" in button:
                    if button.split("->")[0] == "0":
                        nums.add(button.split("->")[1])
                        seq_dict[full_seq] = button.split("->")[1]
                    else:
                        nums.add("0")
                        seq_dict[full_seq] = "0"
                else:
                    nums.add(button * presses)
                    seq_dict[full_seq] = button * presses

            else:
                for button in seq:
                    self.out, limited = self.parse_button(button)
                if self.debug:
                    print(f"Display output is {self.out}")
                nums.add(self.out)
                seq_dict[full_seq] = self.out

        return nums, seq_dict

    def possible_numbers(self, presses):
        nums = set()
        seq_dict = {}
        if presses == "inf":
            for i in range(1, 8):
                nums, seq_dict = self.run_sequences(
                    presses=i, nums=nums, seq_dict=seq_dict
                )
        else:
            for i in range(1, presses + 1):
                nums, seq_dict = self.run_sequences(
                    presses=i, nums=nums, seq_dict=seq_dict
                )
        return nums

    def sum(self, presses=3):
        nums = self.possible_numbers(presses)
        if self.debug:
            print(nums)
        nums.add("0")
        return sum([int(num) for num in nums])


instr1 = Display(init="123")
assert instr1.octal() == ("173", False)
instr2 = Display(init="74")
assert instr2.octal() == ("112", False)


test_microwave = Display(test_data.split())

# assert test_microwave.sum() == 4268

# # with open("../input_data/05_Rhythmic_Factory.txt") as file:
# #     buttons = file.read().strip().split()

# # answer_microwave = Display(buttons)
# # answer_1 = answer_microwave.sum()
# # print(answer_1)

print(test_microwave.sum(presses="inf"))
