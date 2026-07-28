"""
Topic: Funtions
Author: Siddik Imran Gadkari
Date: 28 July 2026

Description:
This program demonstrates the use of Funtions in Python.
"""
"""
Funtion is the block of specific tasks
"""
# init funtions
def functionName(parameter1,parameter2):
    #statements or task
    pass

def sum(a,b): #sum(parameter1,parameter2)
    sum = a+b
    print(sum)

sum(5,10) # o/p: 15 sum(argument1,argument2)


def hlo():
    print("Hello")

hlo() #o/p:Hello
hlo() #o/p:Hello
hlo() #o/p:Hello
hlo() #o/p:Hello
hlo() #o/p:Hello

def avg(n1,n2,n3):
    sum = n1+n2+n3
    avg = sum/3
    print("Avg:",avg)

avg(10,17,3) # o/p:Avg: 10.0

# default Arguments

def sum( a = 12 , b = 7 ):
    print(a+b)

sum()

list = [10,24,64,58,94,65,86,565,56]
def funlen(a):
    print("Lenght of list:",len(a))
funlen(list)

list = [10,24,64,58,94,65,86,565,56]

def print_list(list):
    for i in list:
        print(i,end=" ") # used for printing output in signle line by default it is end = "\n"
                        # o/p: 10 24 64 58 94 65 86 565 56 
print_list(list)
print()


def print_fact(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    print(n,"factorial is:",fact)

n = int(input("Enter a no: "))
print_fact(n)

def dollar_inr(d):
    dollar_price= 95.86
    inr = d * dollar_price
    print(d,"Dollars =",inr,"INR")
d = int(input("Enter amount to convert into INR: "))
dollar_inr(d)
