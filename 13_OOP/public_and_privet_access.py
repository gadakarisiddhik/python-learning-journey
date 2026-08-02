"""
Topic: Public And Privet Access
Author: Siddik Imran Gadkari
Date: 2 Aug 2026

Description:
This program demonstrates the use of Public And Privet Access in Python.
"""

#access is Public
class Info:
    user_id = "Siddik"
    password = 1326

i = Info()
print(i.user_id) #o/p: Siddik
print(i.password) #o/p: 1326

#After Create Privet access
class bank_acc:

    acc_name = "Siddhik Imran Gadkar"
    __acc_no = 890356034318 #use double underscroll "_ _" for making privet access , __acc_no
    __acc_pass = 1326 #use double underscroll "_ _" for making privet access , __acc_pass

user  = bank_acc()
print("Customer Name:",user.acc_name) #o/p: Customer Name: Siddhik Imran Gadkar
# print("Customer Acc no:",user.__acc_no)          #o/p: AttributeError: 'bank_acc' object has no attribute '__acc_no'
# print("Customer Acc Pass:",user.__acc_pass)      #o/p: AttributeError: 'bank_acc' object has no attribute '__acc_no'

class Privet_methods:

    def new(self):
        print("Hello This is Public Method")
    def __new1(self):
        print("This is Privet Method!")

p = Privet_methods()
p.new() #o/p : Hello This is Public Method
p.__new1() #o/p : AttributeError: 'Privet_methods' object has no attribute '__new1'

