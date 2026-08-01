"""
Topic: Constructor & Methos
Author: Siddik Imran Gadkari
Date: 1 Aug 2026

Description:
This program demonstrates the use of Constructor & Methos in Python.
"""
#creating Constructor, __init__()
class Student:
    def __init__(self):
        print("adding new student....")
s1 = Student() #o/p: adding new student....
print("\n")

class Car:
    def __init__(self,name,no):
        self.name = name
        self.no = no
        print("Constructor call automaticaly...")

c1 = Car("BMW","MH-09-SS-8080")
print("Car Name:",c1.name,"\nCar Number:",c1.no) 

print("\n")

c2 = Car("Mercedise","MH-09-SS-8000")
print("Car Name:",c2.name,"\nCar Number:",c2.no)
print("\n")
"""
o/p: 

Constructor call automaticaly...
Car Name: BMW 
Car Number: MH-09-SS-8080


Constructor call automaticaly...
Car Name: Mercedise 
Car Number: MH-09-SS-8000
"""

class Stud:
    dept = "Btect AIML" #Class Attribute
    clg = "D.Y.Patil Agricluture and Technical University" #Class Attribute  
    def __init__(self,name,div):
        self.name = name  #Obj Attribute > Class Attribute
        self.div = div  #Obj Attribute

s1 = Stud("Siddhik","B")
print("Name:",s1.name,"\nDivision:",s1.div,"\nDepartment:",s1.dept)

print("\n")

s2 = Stud("Jaid","C")
print("Name:",s2.name,"\nDivision:",s2.div,"\nDepartment:",s2.dept)
print("\n")

# Method is Class 
class Info:

    def __init__(self,name,mark):
        self.name = name
        self.mark = mark

    def show_info(self):
        print("Hello",self.name,",\nYou have:",self.mark,"marks")

s1 = Info("Siddhik",84)
s1.show_info()
print("\n")

class Print_avg:
    def __init__(self,name,sub1,sub2,sub3):
        self.name = name
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3

    def get_avg(self):
        total_marks = self.sub1+self.sub2+self.sub3
        avg = total_marks/3
        print("Name:",self.name)
        print("Total Marks:",total_marks,"\nAverage:",avg)

# name = input("Enter Your Name: ")
# sub1 = int(input("Subject 1: "))
# sub2 = int(input("Subject 2: "))
# sub3 = int(input("Subject 3: "))

name = "Siddik"
sub1 = 88
sub2 = 84
sub3 = 36

s1 = Print_avg(name,sub1,sub2,sub3)
s1.get_avg()
print("\n")

#Static Methods , Static methods that don't use self parameter (Worl at class level)
class Static:

    @staticmethod # this is used for create static methods
    def show(): #not use self parameter
        print("hello this is Static Method")

s1 = Static()
s1.show() #o/p: hello this is Static Method