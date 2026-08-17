Choise=int(input("For Login Click 1: "))
print("---------------------------------------------------------------")
if Choise==1:
    name = input("Enter your name: ")
    cusId = int(input("Enter your Customer ID: "))
    month = input("Enter your Month: ")
    Unit = int(input("Enter your Unit: "))
    print("---------------------------------------------------------------")
    print("Customer Name:", name)
    print("Customer ID:", cusId)
    print("Month:", month)
    print("Unit:", Unit)
    if Unit <= 100:
        cost = Unit * 5
        print("Your Bill is:", cost)
    elif Unit >= 100 and Unit <= 200:
        cost = Unit * 10
        print("Your Bill is:", cost)
    elif Unit >= 200 and Unit <= 300:
        cost = Unit * 15
        print("Your Bill is:", cost)
    elif Unit > 300:
        cost = Unit * 20
        print("Your Bill is:", cost)
    print("Thank You")
else:
    print("Invalid Choise")