"""
Topic: Inheritance
Author: Siddik Imran Gadkari
Date: 2 Aug 2026

Description:
This program demonstrates the use of Inheritance in Python.
"""
#Creating Inheritance

class Car:

    @staticmethod
    def start():
        print("Car Started....")

    @staticmethod
    def stop():
        print("Car Stoped!")

class Bmw(Car):

    def __init__(self,name,date):
        self.name = name
        self.date = date

car1 = Bmw("BMW-M4",2020)
car2 = Bmw("BMW-M5",2019)

print(car1.name)
print(car1.date)

print("Condition:",car1.start())
print(car1.stop())