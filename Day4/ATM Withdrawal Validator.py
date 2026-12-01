# ATM Withdrawal Validator
# Initial balance = Rs. 15,000
# Criteria
# 1. Ask the user to enter a withdrawal amount.
# 2. Convert the input into a numeric value.
# 3. Handle non-numeric input using ValueError.
# 4. If the withdrawal amount exceeds the available balance, deliberately raise ValueError with an appropriate message.
# 5. If the withdrawal amount is less than or equal to zero, deliberately raise ValueError with an appropriate message.
# 6. If the amount is valid, deduct it from the balance.
# 7. Use else to display the successful transaction message and remaining balance.
# 8. Use finally to print "ATM session completed."

def withdraw(b,a):
    if(a>b):
        raise ValueError("Insufficient Balance!!")
    elif(a<=0):
        raise ValueError("Withdraw Amount must be greater than 0")
    else:
        b= b-a
        return b


balance= 15000

try:
    amnt= float(input("Enter withdraw amout"))

    remaining = withdraw(balance,amnt)
except TypeError:
    print("Type Error occured !! ")

except ValueError as err:
    print("Withdraw failed,",err)

else:
    print("Withdraw successfull , Remaining amount:",remaining)
finally:
    print("ATM Session completed")

