# -*- coding: utf-8 -*-
"""Map, Filter, Reduce


Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

from functools import reduce

nums = [1, 2, 3, 4, 5]
doubles = list(map(lambda x: x * 2, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))
sum_all = reduce(lambda a, b: a + b, nums)

print("Doubles:", doubles)
print("Evens:", evens)
print("Sum of all:", sum_all)