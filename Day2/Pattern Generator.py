# a siple program to print pattern


for i in range(1,6):
    print("*"*i)
    
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()



for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for k in range(i) :
        print("*")
    print()      