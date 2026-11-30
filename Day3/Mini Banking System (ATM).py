# Mini Banking System (ATM)

def show_balance(b):
    return b;

def deposite(initial):
    deposite_amount= float(input("enter deposite amount: "))
    if(deposite_amount<=0):
        print("Deposite amount must be greater than")
        return initial
    else:
        print("Deposite Successful")
        return initial + deposite_amount

def withdraw(initial ):
    withdraw_amount=float(input("Enter withdraw ammount: "))
    if(withdraw_amount<=0 or withdraw_amount>initial):
        print("withdraw amount must be greater than 0 ")
        return initial
    else:
        print("Withdraw Successful")
        return initial - withdraw_amount 

balance =10000
pin=1234
chances=3
choice = 0
while(chances!=0):
    upin=int(input("Enter pin number:- "))
    if upin != pin:
            chances-=1
            if(chances==0):
                print("U entered wrng pin 3 time , program terminated!!")
                break
            else:
                print("Wrong PIN! You have", chances, "more chances.")
    else:
        print("pin is valid\n")
        chances=0
        while choice != 4:            

    
            print("1. Check Balance")
            print("2. Deposite money")
            print("3. withdraw money")
            print("4. Exit")

            choice = int(input("What's your choice? "))

            match choice:

                case 1:
                    print("Your account currently has Rs. ",show_balance(balance))

                case 2:
                    balance=deposite(balance)
                    
                    print("updated balance Rs.",balance)

                case 3:
                    balance=withdraw(balance)
                    print("updated balance Rs.",balance)
                    

                case 4:
                    print("Program exicuted successfully")
                    break

                case _:
                    print("Wrong Choice!!")

            answer = input("Do you want to continue? (yes/no): ").lower().strip()

            if answer == "no":
                print("Thank you for use ATM!")
                break