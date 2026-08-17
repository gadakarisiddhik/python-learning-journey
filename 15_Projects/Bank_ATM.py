class Bank_atm:
    branch = "SBI"
    Loc = "Kolhapur"
    def __init__(self,acc_no,balance):

        # self.cradit_amount = cr_amout
        # self.debit_amount = de_amout
        self.acc_no = acc_no
        self.balance = balance

    def debit(self,debit_amount):
        if self.balance < debit_amount:
             print("Low Balance!")
             print("Balance: ",self.balance)
        else:
            self.balance -= debit_amount
            print("....................................................................")
            print("--------Recipt--------")
            print("Money Withdrawal Successfully...")
            print("Account No:",self.acc_no)
            print("Debited Amount:",debit_amount)
            print("Avilable Balance:",self.balance)
            print("Branch:",self.branch)
            print("Location:",self.Loc)
            print("....................................................................")

    def cradit(self,cradit_amount):
        self.balance += cradit_amount
        print("....................................................................")
        print("--------Recipt--------")
        print("Money Credited Successfully...")
        print("Account No:",self.acc_no)
        print("Created Amount:",cradit_amount)
        print("Avilable Balance:",self.balance)
        print("Branch:",self.branch)
        print("Location:",self.Loc)
        print("....................................................................")

def activity():

    while True:

        option = {
            1 : "Withdrawal Money",
            2 : "Add Money",
            3 : "Check Balance"
        }

        print(option)
        op = int(input("Enter Option: "))
        if op == 1:

            try:

                acc = int(input("Enter Your Account No: "))
                bal = int(input("Enter Old Balance: "))
                deb = int(input("Enter You Want to withdrawal Money: "))

                if 99 > deb or 10000 < deb:
                         print("limit!")
                         print("100 to 10000")
                else:
                    print("Loading.....")
                    user1 = Bank_atm(acc,bal)
                    user1.debit(deb)

            except Exception as e:
                # print(e)
                print("Enter Valid informatio!")

        elif op == 2:

            try:
                acc = int(input("Enter Your Account No: "))
                bal = int(input("Enter Old Balance: "))
                cre = int(input("Enter You Want to Add Money: "))
                if 99 > cre or 10000 < cre:
                    print("limit!")
                    print("100 to 10000")
                else:
                    print("Loading.....")
                    user1 = Bank_atm(acc,bal)
                    user1.cradit(cre)

            except Exception as e:
                # print(e)
                print("Enter Valid informatio!")

        elif op == 3:
            print("System server is down")

        else:
            print("Wrong Option Enterd")

activity()