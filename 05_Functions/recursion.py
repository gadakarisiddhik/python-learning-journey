"""
Topic: Funtions
Author: Siddik Imran Gadkari
Date: 28 July 2026

Description:
This program demonstrates the use of Funtions in Python.
"""
"""
when a funtion call it self repeatedly
"""

# printing 5,4,3,2,1 using recursion funtion

# def show(n):
#     if(n == 0):
#         return
#     print(n,end=" ")
#     show(n-1)
# show(5) # o/p: 5 4 3 2 1 

def cal_fact(n):
    if (n == 1 and n == 0):
        return 1
    return cal_fact(n-1) * n
n = 5
print(cal_fact(4))