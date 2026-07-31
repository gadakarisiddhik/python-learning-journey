"""
Topic: Read File Operation
Author: Siddik Imran Gadkari
Date: 31 July 2026

Description:
This program demonstrates the use of Read File Operation in Python.
"""

# file = open("File_name","modes") # r : Read mode  w : write mode

file = open("simple.txt","r") #created file for read the data
data = file.read() # read the data 

print(data) # print overall existing data in our file
print(type(data)) #retrun type of data in this case 
file.close()
"""
o/p : 

hello 
i am siddhik 
<class 'str'>
"""

file = open("simple.txt","r")
data = file.read(5)

print("Frist 5 letters:",data)
print(type(data))
file.close()
"""
o/p:

i am siddhik 
<class 'str'>
Frist 5 letters: hello
<class 'str'>
"""
file = open("demo.txt","r")

data = file.readline()
print(data)

data2 = file.readline()
print(data2)

file.close()