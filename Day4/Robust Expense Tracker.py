
# Robust Expense Tracker
expenses = [
    {"name": "Lunch", "amount": 250},
    {"name": "Bus fare", "amount": 50},
    {"name": "Books", "amount": 1200}
]

def add_expenses(expenses):
    n = input("enter name of new expense: ")
    a = float(input("Enter amount for new expense: "))
    if(a <= 0):
       raise ValueError("Amount must be greater than zero.")
    else:
         expenses.append({"name": n, "amount": a})


def show_expenses(expenses):
    for index, expense in enumerate(expenses):
     print(index, expense)


def remove_expense(expenses):
    index = int(input("Enter the index u want to remove :"))
    if index < 0 or index >= len(expenses):
        raise IndexError("Invalid expense index")

    removed = expenses.pop(index)
    print("Removed expense:", removed)


def total_expense(expenses):
    total = 0
    for exp in expenses:
        total = total + exp["amount"]

    print("Total expense is Rs.", total)


def above500(expenses):
    new =  [exp for exp in expenses if exp["amount"] > 500]
    print("expenses above rs 500 are")
    print(new)


def display(expenses):
    new = {exp["name"]: exp["amount"] for exp in expenses}
    print(new)


while(True):
    try:
            print("\n========== !!EXPENSE TRACKER!! ==========")
            print("1. Add expense")
            print("2. Display all expenses with index")
            print("3. Remove expense by index")
            print("4. Display total expenses")
            print("5. Display expenses above Rs. 500")
            print("6. Display expense name and amount")
            print("7. Exit")
        
            choice = int(input("\nEnter your choice: "))
        
            match choice:
                case 1:
                    add_expenses(expenses)
        
                case 2:
                    show_expenses(expenses)
        
                case 3:
                    remove_expense(expenses)
        
                case 4:
                    total_expense(expenses)
        
                case 5:
                    above500(expenses)
                
                case 6:
                    display(expenses)
        
                case 7:
                    print("Exiting program...")
                    break;
        
                case _:
                    print("Invalid choice!")

            
    except ValueError as err:
        print("Error!,", err)
    except IndexError as err:
        print("Error!", err)
            
    
    print("Have a good day , bye bye !!")
