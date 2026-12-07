n = int (input("Enter a  positive number :"))
if n < 0 :
    print("Please enter a positive number.")
elif n == 0 :
    print("The factorial of 0 is 1.")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
        print(f"The factorial of {n} is : {factorial}")