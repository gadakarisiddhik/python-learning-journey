#slicing index in string--
# str = "Siddik_Gadkari"
# print(str[1:4]) #o/p = idd
# print(str[7:14]) #o/p = Gadkari
# print(str[0:len(str)]) #o/p = Siddik_Gadkari

#Negative Indexing Slicing--
# str = "Apple_Mango"
# print(str[-11:-6]) #o/p = Apple 

#String Functions--
# str = "i am a coder."
# print(str.endswith("er")) #o/p = flase
# print(str.capitalize()) #o/p = I am a coder.
# print(str.replace("a","G")) #o/p = i Gm G coder.

# num = int(input("Enter a Number: "))
# if(num % 2 ==0):
#     print(num,"is even")
# else:
#     print(num,"is Odd")

# n1 = int(input("Enter 1st no: "))
# n2 = int(input("Enter 2st no: "))
# n3 = int(input("Enter 3st no: "))

# if(n1 > n2 and n1>n3):
#     print(n1,"is lagers")
# elif(n2 > n1 and n2>n3):
#     print(n2,"is lager")
# else:
#     print(n3,"is lager")

# n = int(input("Enter a no: "))
# if(n % 7 == 0):
#     print(n,"is multiple of 7")
# else:
#     print(n,"is not multiple of 7")

# movies = [] 

# m1 = input("enter fev movie: ")
# m2 = input("enter fev movie: ")
# m3 = input("enter fev movie: ")

# movies.append(m1)
# movies.append(m2)
# movies.append(m3)

# print("Your Fev Movies are: ",movies)

# list = [1,2,3,4,3,2,1]

# copy  = list.copy()
# copy.reverse()
# print("OG List:",list)
# if (copy == list):
#     print("it is a Palindrome",copy)
# else:
#     print("it is not palindrome!",copy)

# tuple = ("C","D","A","A","B","B","A")
# print(tuple.count("A"))

# dic = {
#     "table" : ["A piece of furniture","List of facts and figures"],
#     "Cat" : "A small animal"
# }
# print(dic)

# subject = {"Python","Java","C++","Python","JavaScript","Java","Python","Java","C++","C"}
# print(subject)
# print("Total Class Rooms:",len(subject))

# info = {}

# s = input("Enter Subject Name: ")
# m = int(input("Enter Subject Marks: "))
# info.update({s:m})

# s = input("Enter Subject Name: ")
# m = int(input("Enter Subject Marks: "))
# info.update({s:m})

# s = input("Enter Subject Name: ")
# m = int(input("Enter Subject Marks: "))
# info.update({s:m})
# print(info)

# set = {9, 9.0}
# print(set)

# list = [1,4,55,6678,55,4164,112,54,22,12,45,100,15,45,68,77]
# for val in list:
#     print(val)
# print("\n")

# tuple = (1,4,55,6678,55,4164,112,54,22,12,45,100,15,45,68,77)
# idx = 0
# key = int(input("Enter you want to find no: "))
# for val in tuple:
#     idx += 1
#     if (key == val):
#         print(key,"is found at",idx-1,"position")
#         break
#     else:
#         print("Founding......")

# for i in range(100,0,-1):
#     print(i)

# print("\n")

# no = int(input("Enter no for creat table: "))
# for i in range(1,11):
#     print(no,"*",i,"=",i*no)

# n = int(input("Enter no: "))
# i = 1
# sum = 0
# while (i <= n):
#     sum += i
#     i += 1
# print("Sum:",sum)

# print("\n")

# n = int(input("Enter no: "))
# fact = 1
# for i in range(1,n+1):
#     fact *= i

# print(n,"Factorial is:",fact)

# def cal_sum(n):
#     if n == 0:
#         return 0
#     return cal_sum(n-1) + n


# n = int(input("Enter no: "))
# sum = cal_sum(n)
# print(sum)

# def show(list,idx):
#     if idx == len(list):
#         return
#     print(list[idx])
#     show(list,idx+1)

# idx = 0 
# list = ["Banana","Litchi","Apple"]

# show(list,idx)

# file = open("Practice.txt","r")
# data = file.read()
# new_data = data.replace("python","C++")
# print(new_data)
# file.close()

# file = open("D:\\python-learning-journey\\11_File_Handling\\Practice.txt","w")
# file.write(new_data)
# file.close()

# with open("D:\\python-learning-journey\\11_File_Handling\\Practice.txt","r") as file:
#     data = file.read()
#     word = "learning"
#     if (data.find(word)) != -1:
#         print("Found")
#     else:
#         print("not found")

# def read_line(word):
#     # word = "everyon"
#     data = True
#     line_no = 1 
#     with open("D:\\python-learning-journey\\11_File_Handling\\Practice.txt","r") as file:
#         while data :
#             data = file.readline()
#             if(word in data):
#                 print(word,"Founded at line no:",line_no)
#                 return
#             line_no += 1
#     return -1


# word = input("Enter Check Word: ")
# read_line(word)

# with open("D:\\python-learning-journey\\11_File_Handling\\Practice.txt","r") as file:
#     data = file.read()
#     counter = 0
#     num = data.split(",")
#     print(num)
#     for val in num:
#         if (int(val) % 2 == 0):
#             counter += 1

#     print(counter)

# class Bank_atm:
#     branch = "SBI"
#     Loc = "Kolhapur"
#     def __init__(self,acc_no,balance):

#         # self.cradit_amount = cr_amout
#         # self.debit_amount = de_amout
#         self.acc_no = acc_no
#         self.balance = balance

#     def debit(self,debit_amount):
#         if self.balance < debit_amount:
#              print("Low Balance!")
#              print("Balance: ",self.balance)
#         else:
#             self.balance -= debit_amount
#             print("....................................................................")
#             print("--------Recipt--------")
#             print("Money Withdrawal Successfully...")
#             print("Account No:",self.acc_no)
#             print("Debited Amount:",debit_amount)
#             print("Avilable Balance:",self.balance)
#             print("Branch:",self.branch)
#             print("Location:",self.Loc)
#             print("....................................................................")

#     def cradit(self,cradit_amount):
#         self.balance += cradit_amount
#         print("....................................................................")
#         print("--------Recipt--------")
#         print("Money Credited Successfully...")
#         print("Account No:",self.acc_no)
#         print("Created Amount:",cradit_amount)
#         print("Avilable Balance:",self.balance)
#         print("Branch:",self.branch)
#         print("Location:",self.Loc)
#         print("....................................................................")

# def activity():

#     while True:

#         option = {
#             1 : "Withdrawal Money",
#             2 : "Add Money",
#             3 : "Check Balance"
#         }

#         print(option)
#         op = int(input("Enter Option: "))
#         if op == 1:

#             try:

#                 acc = int(input("Enter Your Account No: "))
#                 bal = int(input("Enter Old Balance: "))
#                 deb = int(input("Enter You Want to withdrawal Money: "))

#                 if 99 > deb or 10000 < deb:
#                          print("limit!")
#                          print("100 to 10000")
#                 else:
#                     print("Loading.....")
#                     user1 = Bank_atm(acc,bal)
#                     user1.debit(deb)

#             except Exception as e:
#                 # print(e)
#                 print("Enter Valid informatio!")

#         elif op == 2:

#             try:
#                 acc = int(input("Enter Your Account No: "))
#                 bal = int(input("Enter Old Balance: "))
#                 cre = int(input("Enter You Want to Add Money: "))
#                 if 99 > cre or 10000 < cre:
#                     print("limit!")
#                     print("100 to 10000")
#                 else:
#                     print("Loading.....")
#                     user1 = Bank_atm(acc,bal)
#                     user1.cradit(cre)

#             except Exception as e:
#                 # print(e)
#                 print("Enter Valid informatio!")

#         elif op == 3:
#             print("System server is down")

#         else:
#             print("Wrong Option Enterd")

# activity()


    
class Student:
    def __init__(self,Maths,ML,Python,AI):
        self.Maths = Maths
        self.ML = ML
        self.Python = Python
        self.AI = AI

        self.Per = ((self.Maths + self.ML + self.Python + self.AI)/200) * 100

sub1 = int(input("Enter Mark: "))
sub2 = int(input("Enter Mark: "))
sub3 = int(input("Enter Mark: "))
sub4 = int(input("Enter Mark: "))
s1 = Student(sub1,sub2,sub3,sub4)
print(s1.Per,"%")
