"""
Topic: With Syntax in Python
Author: Siddik Imran Gadkari
Date: 31 July 2026

Description:
This program demonstrates the use of With Syntax in Python in Python.
"""
with open("simple.txt","r") as f:
     data  = f.read()           #close function not require
     print(data)
"""
o/p: 

i am learning python
then move to ML
then move to ML
"""

with open("demo.txt","w") as f:
    f.write("write With Syntax")           #close function not require

with open("demo.txt","r") as f:
    data  = f.read() 
    print(data)

"""
demo.txt : hello
o/p:

write With Syntax
"""