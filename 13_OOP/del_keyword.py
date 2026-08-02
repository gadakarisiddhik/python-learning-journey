"""
Topic: Delete Keyword
Author: Siddik Imran Gadkari
Date: 2 Aug 2026

Description:
This program demonstrates the use of Delete Keyword in Python.
"""
"""
Used to delete object properties or object itself
"""
class Student:
    def __init__(self,name):
        self.name = name

s1 = Student("Siddik")
print("Print name Befor deteting Object, Name:",s1.name) #o/p: Print name Befor deteting Object, Name: Siddik

del s1

# print("Print name after deleting object, Name:",s1.name)   #o/p: NameError: name 's1' is not defined