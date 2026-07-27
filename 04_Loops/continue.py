"""
Topic: Continue Statement
Author: Siddik Imran Gadkari
Date: 27 July 2026

Description:
This program demonstrates the use of Continue Statement in Python.
"""

"""
Terminate the current iteration & continues exicution of the loop with  the next iteration.
"""

i = 1
while i <= 5:

    if(i == 3):
        i+=1
        continue
    print(i) # o/p:1 2 4 5
    i += 1

print("\n")

i = 1
while i <= 20:
    if(i % 2 == 0):
        i+=1
        continue
    print(i,"is odd") 
    i += 1

print("\n")

i = 1
while i <= 20:
    if(i % 2 != 0):
        i+=1
        continue
    print(i,"is even") 
    i += 1