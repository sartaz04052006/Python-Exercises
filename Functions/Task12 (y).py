# 1. Lambda function to find the square of a number
square = lambda x: x ** 2

# 2. Lambda function to find the cube of a number
cube = lambda x: x ** 3

# 3. Lambda function to check whether a number is even (returns True or False)
is_even = lambda x: x % 2 == 0

# 4. Lambda function to find the larger of two numbers
find_larger = lambda a, b: a if a > b else b

# Demonstrations:
num1, num2 = 4, 7
print(f"Square of {num1}: {square(num1)}")
print(f"Cube of {num1}: {cube(num1)}")
print(f"Is {num1} even? {is_even(num1)}")
print(f"Is {num2} even? {is_even(num2)}")
print(f"The larger of {num1} and {num2} is: {find_larger(num1, num2)}")