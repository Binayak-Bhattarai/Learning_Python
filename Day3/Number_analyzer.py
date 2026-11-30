# Write a Python program using functions that:
# 1. Takes an integer input from the user.
# 2. Creates a function named analyze_number(num).
# 3. The function must:
#    - Determine whether the number is positive, negative or zero.
#    - Determine whether it is even or odd (zero is even).
# 4. Print the results inside the function.



def analyze_number(num):
    if(num<0):
        if(num%2==0):
             print("Number is negative and even")    
        else:
             print("Number is negative and odd")

    elif(num==0):
        print("number is zero and even")
    else:
        if(num%2==0):
            print("Number is positive and even")    
        else:
            print("Number is positive and odd")



n= int(input("enter a number :"))

analyze_number(n);

       