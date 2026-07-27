"""
Topic: For Loop
Author: Siddik Imran Gadkari
Date: 27 July 2026

Description:
This program demonstrates the use of For Loop in Python.
"""

# Printing list using for loop
list = [10,24,64,58,94,65,86,565,56]
for items in list:
    print(items) # o/p: 10 to 56

print("\n")

# Printing string list using for loop
fruits = ["Banana","Litchi","Apple"]
for fruit in fruits:
    print(fruit) #o/p: Banana to Apple

print("\n")

# printing tuple values
tup = (88,72,62,14,93,1,46)
for val in tup:
    print(val)

print("\n")

# printing dictionary values
info = {
    "key" : "Value",
    "Name" : "Siddhik",
    "Learning" : "Python"
}
for val in info:
    print(val)

print("\n")

# range function range(Start?,Stop,Step?), Starting values and Step is optional but stop is not
print(range(5)) #o/p : range(0, 5)

# range(stop)

for i in range(10):
    print(i)

print("\n")

# range(start?,stop)

no = int(input("Enter no: "))
for i in range(1,11):
    print(no,"*",i,"=",no*i)

print("\n")

# range(start?,stop,step?)

for i in range(2,100,2):
    print(i)
