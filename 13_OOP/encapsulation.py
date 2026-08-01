"""
Topic: Data Encapsulation
Author: Siddik Imran Gadkari
Date: 1 Aug 2026

Description:
This program demonstrates the use of Data Encapsulation in Python.
"""
"""
Data Encapsulation = Wrapping data and funtion into a single unit(object). En - Capsul - lation
"""
class Info:

    def __init__(self,name,mark):
        self.name = name #data
        self.mark = mark #data

    def show_info(self): #function
        print("Hello",self.name,",\nYou have:",self.mark,"marks")

s1 = Info("Siddhik",84)
s1.show_info() 

"""
A single object contains the data and method is called as Encapsulation
"""

"""
o/p:

Hello Siddhik ,
You have: 84 marks 
"""