
# Create a program that calculates a restaurant bill including service charge.

# Requirements:
# 1. Take the food bill amount as input.
# 2. Create a function named calculate_bill().
# 3. The function must accept:
#    - bill_amount
#    - service_charge with a default value of 10 (10%).
# 4. Inside the function:
#    - Calculate the service charge.
#    - Calculate the total bill.
#    - Return both values.
# 5. Outside the function, display the food bill, service charge amount and total bill.

def calculate_bill(bill,sc=10):
    s_charge= (sc/100)*bill
    t_bill=bill + s_charge
    return s_charge,t_bill
    

bill_amt = float(input("enter bill amount:"))

service_charge,final_amount= calculate_bill(bill_amt)

print("Original bill aount :",bill_amt)
print("service charges:", service_charge)
print("final bill amount :",final_amount)

S_C = float(input("enter service charges in %:"))
service_charge,final_amount= calculate_bill(bill_amt,S_C)

print("Original bill aount :",bill_amt)
print("service charges:", service_charge)
print("final bill amount :",final_amount)