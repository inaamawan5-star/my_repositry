print("Calculator..")
num1=float(input("Enter the first number: "))
num2=float(input("Enter the second number: "))
print("which operation do you want to do, Make a choice")
print("The choices are limited,choices(+,-,*,/)")
print("press 1 for (+) , 2 for (-) , 3 for (*) , 4 for (/) ")
choice=int(input("Enter your choice:"))
print(f"Your choice:" ,choice)
if(choice==1):
    print(f"result is : {num1+num2}")
elif(choice==2):
    print(f"result is : {num1-num2}")
elif(choice==3):
    print(f"result is : {num1*num2}")
elif(choice==4):
    print(f"result is : {num1/num2}")