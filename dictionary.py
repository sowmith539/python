# -*- coding: utf-8 -*-
"""Dictionary

Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

student = {"name": "Sowmith", "age": 21, "marks": 90}
print("Student Details:")

for key, value in student.items():
    print(key, ":", value)

student["grade"] = "A"
print("Updated Dictionary:", student)