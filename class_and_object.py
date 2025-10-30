# -*- coding: utf-8 -*-
"""Class and Object


Original file is located at
    https://colab.research.google.com/drive/19jAxKcbO1U2Sb3ZsxGnstB2IkEPRnec3
"""

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def display(self):
        print("Student Name:", self.name)
        print("Grade:", self.grade)

s1 = Student("Sandeep", "A")
s1.display()