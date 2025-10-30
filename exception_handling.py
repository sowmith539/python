# -*- coding: utf-8 -*-
"""Exception Handling


Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except ValueError:
    print("Error: Please enter a valid number!")