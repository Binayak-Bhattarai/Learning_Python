# Number Toolkit

def is_prime(num):
    count = 0

    if num < 0:
        print("Enter a positive number")

    elif num == 0 or num == 1:
        print("Number is neither prime nor composite")

    else:
        for i in range(2, num):
            if num % i == 0:
                count += 1
                break

        if count == 0:
            print(num, "is a prime number")
        else:
            print(num, "is a composite number")


def fact(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * fact(num-1)


def sum_digits(num):
    total = 0

    while num > 0:
        digit = num % 10
        total += digit
        num = num // 10

    print("Sum of digits:", total)


def getnum():
    num = int(input("Enter a number: "))

    if num < 0:
        print("Enter a positive number")
        return getnum()
    else:
        return num


while True:

  
    print("1. Check Prime")
    print("2. Calculate Factorial")
    print("3. Sum of Digits")
    print("4. Exit")

    choice = int(input("What's your choice? "))

    match choice:

        case 1:
            n = getnum()
            is_prime(n)

        case 2:
            n = getnum()
            print("Its factorial is:", fact(n))

        case 3:
            n = getnum()
            sum_digits(n)

        case 4:
            print("Program exited successfully")
            break

        case _:
            print("Invalid Choice!!")

    answer = input("\nDo you want to continue? (yes/no): ").lower().strip()

    if answer == "no":
        print("Thank you!")
        break