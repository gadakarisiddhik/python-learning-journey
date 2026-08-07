"""
Topic: Inheritance
Author: Siddik Imran Gadkari
Date: 2 Aug 2026

Description:
This program demonstrates the use of Inheritance in Python.
"""
# #Creating Inheritance and single Inheritance
class Car:
    
    @staticmethod
    def start():
        print("Started......")

    @staticmethod
    def stop():
        print("......Stoped")

class ToyotaCar(Car):
    def __init__(self,brand):
        self.brand = brand

class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type

car = Fortuner("Petrol")
car.start()


#Multiple Inheritance
class A:
    varA = "Welcome to class A"

class B:
    varB = "Welcome to class B"

class C(A,B):
    varC = "Welcome to class C"

c = C()
print(c.varC)
print(c.varB)
print(c.varA)