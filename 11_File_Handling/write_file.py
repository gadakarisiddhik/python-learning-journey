"""
Topic: Write file Operation
Author: Siddik Imran Gadkari
Date: 31 July 2026

Description:
This program demonstrates the use of Write file Operation in Python.
"""
file = open("demo.txt","w") #file open with write mode
file.write("hello") #write funtion 
file.close()

file = open("demo.txt","r")
data = file.read() 
print(data)
file.close()
"""
o/p :
hello
"""


file = open("simple.txt","a") #file open with append mode, in this whenever you write file data insert into last of the file
file.write("\nthen move to ML")
file.close()

file = open("simple.txt","r")
data = file.read()
print(data)
file.close()
"""
simple.txt : i am learning python
o/p:
i am learning python
then move to ML
"""