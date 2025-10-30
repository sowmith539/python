# -*- coding: utf-8 -*-
"""If-Else Condition


Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

num = int(input("Enter a number: "))

if num > 0:
    print(num, "is Positive")
elif num == 0:
    print("The number is Zero")
else:
    print(num, "is Negative")

print("Condition check completed.")