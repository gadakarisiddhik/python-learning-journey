"""
Topic: Abstraction
Author: Siddik Imran Gadkari
Date: 1 Aug 2026

Description:
This program demonstrates the use of Abstraction in Python.
"""
"""
Abstraction = Hiding the implementation details of a class and only showing the essntial features to the user
"""
class Car:
    def __init__(self):
        self.accelation = False
        self.clutch = False
        self.breakk = False

    def start_car(self):
        self.clutch = True

        if self.clutch == True:
            self.accelation = True

            if self.accelation == True:
                print("Car is Started.....")
                self.breakk = True

c1 = Car()
c1.start_car() # o/p : Car is Started.....
"""
Hiding the complex code from the user only showing essntial Output
"""

           