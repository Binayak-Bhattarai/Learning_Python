marks=[]



try:
    print("Enter marks for 5 subject:")
    for i in range(0,5):
        m= int(input("Enter marks "))
        if(m<0 or m>100):
            raise ValueError("Marks must be between 0 and 100")
        else:
            marks.append(m)

except  ValueError:
    print("Invalid input! Please enter a numeric value.")

except  ValueError as err:
    print("Invalid input! ",err)    

else:
    total= 0
    for i in marks:
        total+=marks[i];
    percentage= (total/5)

    print(" Total marks:",total)
    print("percentage gained :",percentage)

    if(percentage>=90):
        print("Student passed with A+ grade")
    elif(percentage>=80 and percentage<90):
         print("Student passed with A grade")
    elif(percentage>=70 and percentage<80):
             print("Student passed with B+ grade")
    elif(percentage>=60 and percentage<70):
             print("Student passed with B grade")
    elif(percentage>=50 and percentage<60):
             print("Student passed with C grade")
    else:
         print("student failed , grade F")



finally:
    print("Marks evaluation completed.")