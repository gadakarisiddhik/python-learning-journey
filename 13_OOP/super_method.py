"""
Topic: Super Method
Author: Siddik Imran Gadkari
Date: 7 Aug 2026

Description:
This program demonstrates the use of Super Method in Python.
"""
""""""
class Car:
    def __init__(self,type):
        self.type = type

    @staticmethod
    def start():
        print("Car Stated...")

    @staticmethod
    def stop():
        print("Car Stoped...")

class ToyotaCar(Car):
    def __init__(self,name,type):
        super().__init__(type)
        self.name = name
        super().start()

car = ToyotaCar("Fortuner","Petrol")
print(car.name)
print(car.type)
