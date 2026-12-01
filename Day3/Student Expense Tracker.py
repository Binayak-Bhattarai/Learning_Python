# Student Expense Tracker


def view_expense(data):
    for expense in data:
        print(expense["name"], expense["amount"])


def add_expense(data):
    n= input("Enter name of new expense")
    amt=float(input("Enter amount for new expense"))
    if(amt<=0):
        print("amount must be greater than 0")
    else:
        data.append({
        "name": n,
        "amount": amt})

def remove_expense(data):
    n = input("Enter name of expense you want to remove: ")
    amt = float(input("Enter amount of the expense you want to remove: "))

    for i in data:
        if i["name"] == n and i["amount"] == amt:
            data.remove(i)
            print("Expense removed:", i)
            break
    else:
        print("Expense not found")

    
def calc_total(data):
    total=0
    for amt in data:
        total= total+amt["amount"]
    return total    

expenses = [
    {"name": "Lunch", "amount": 250},
    {"name": "Bus fare", "amount": 50},
    {"name": "Books", "amount": 1200}
]

while True:

  
    print("1. View all expenses")
    print("2. Add an expense")
    print("3. Calculate total expenses")
    print("4. Remove an expense")
    print("5. Exit")
    

    choice = int(input("What's your choice? "))

    match choice:

        case 1:
            view_expense(expenses)

        case 2:
           add_expense(expenses)


        case 3:
            print("Overall Expenses amount : Rs.",calc_total(expenses))

        case 4:
            remove_expense(expenses)  
        case 5:
            print("Program exicuted successfully")
            break

        case _:
            print("Invalid Choice!!")

    answer = input("\nDo you want to continue? (yes/no): ").lower().strip()

    if answer == "no":
        print("Thank you!")
        break



