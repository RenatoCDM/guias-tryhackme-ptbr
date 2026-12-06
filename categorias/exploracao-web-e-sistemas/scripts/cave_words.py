"""Generate candidates from the finite door pattern in the room's hint."""

from itertools import product


for middle in product("h#f", repeat=3):
    for digit_count in (1, 2):
        for digits in product("123", repeat=digit_count):
            for ending in "!@#*":
                print("ed" + "".join(middle) + "".join(digits) + "xf" + ending)
