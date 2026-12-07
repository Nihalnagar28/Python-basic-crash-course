num1= int(input("Enter the first number"))
op= input("Enter operator number")
num2= int(input("Enter the 2nd number"))

if op == "+" :
    print(num1 + num2)
elif op == "-" :
    print(num1 - num2)
elif op == "*" :
    print(num1 * num2)
elif op == "/" :
    print(num1/num2)
elif op == "**" :
    print("Invalid Operation")