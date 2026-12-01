# # 
# Takes two inputs from the user.

# Converts them into integers.

# Calculates their sum, difference, product and division.

# Handles ValueError if the user enters invalid input.

# Handles ZeroDivisionError separately.

# Uses else to display a success message if no exception occurs.

# Uses finally to print "Calculator session ended."

def addition(a, b):
    return a + b

def difference(a, b):
    return a - b

def division(a, b):
    return a / b

def product(a, b):
    return a * b


try:
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))

    s = addition(n1, n2)
    d = difference(n1, n2)
    p = product(n1, n2)
    div = division(n1, n2)

except ValueError:
    print("Invalid input!! Enter integers only")

except ZeroDivisionError:
    print("Can't divide a number by zero!")

else:
    print("Sum:", s)
    print("Difference:", d)
    print("Product:", p)
    print("Division:", div)
    print("All calculations performed successfully.")

finally:
    print("Calculation sesson ended!!")

