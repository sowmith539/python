# -*- coding: utf-8 -*-
"""Fibonacci Series

Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

n = int(input("Enter how many terms: "))
a, b = 0, 1

print("Fibonacci Series:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b