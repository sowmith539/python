# -*- coding: utf-8 -*-
"""Palindrome Check


Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

word = input("Enter a word: ")
reverse = word[::-1]

if word == reverse:
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")

print("Reverse word:", reverse)