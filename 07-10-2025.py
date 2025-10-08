N= input(" enter anme of student : ")
num1= float(input("enter number of first subject = "))
num2= float(input("enter number of second subject = "))
num3= float(input("enter number of third subject = "))
num4= float(input("enter number of fourth subject = "))
num5= float(input("enter number of fifth subject = "))

T=num1+num2+num3+num4+num5
P=T/5

if P>90:
    grade="A"
elif P>89:
    grade="B"
elif P>79:
    grade="C"
else:
    grade="D"

    print("name of student is ", N)
    print("Tota marks = ", T)
    print("Percentage = ", P)
    print("Grade = ",grade)
    


