# Take the original price and discount percentage from the user.

# Create a function named calculate_discount(price, discount).

# Inside the function:
# - Calculate the discount amount.
# - Calculate the final price.
# - return the final price.

# Outside the function, display:
# - Original price
# - Discount amount
# - Final price

def calculate_discount(marked_price,discount):
    discount_amount= (discount/100)*marked_price
    final_price= marked_price-discount_amount
    return final_price,discount_amount


price= float(input("enter marked price of the goods :"))
dis= float(input("enter the given discount percentage :"))

fp,dis_amt= calculate_discount(price,dis)

print("Original price of good :",price)
print("discount amount:", dis_amt)
print("final price :",fp)
