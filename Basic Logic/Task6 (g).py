a = float(input("Enter the first number :"))
operator = input("Enter an operator (+,-,*,/) :")
b = float(input("Enter the second number :"))

if operator == "+" :
    print("Result : ", a + b)
elif operator == "-" :
    print("Result : ", a - b)
elif operator == "*" :
    print("Result : ", a * b)
elif operator == "/" :
    if b == 0 :
        print("Error : Division by zero is not allowed.")
    else:
        print("Result: " , a / b)
else:
    print("Invalid operator")