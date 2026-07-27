"""
Topic: Break Statement
Author: Siddik Imran Gadkari
Date: 27 July 2026

Description:
This program demonstrates the use of Break Statement in Python.
"""

"""
Break Keyword is used for braking the exicution, whenever condition is true
"""

i = 1
while i <= 5:
    print(i)

    if(i==3):
        print("Break the loop")
        break
    i += 1

tuple = (12,2665,4,0,115,66,78,98,44)
key = int(input("Enter your no: "))
i = 0
while i <= len(tuple)-1:

    if(tuple[i] == key):
        print(tuple[i],"no founded at",i,"Position")
        break
    else:
        print(key,"not found at",i,"Postion!")
    i += 1