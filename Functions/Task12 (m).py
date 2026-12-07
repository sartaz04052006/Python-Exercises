def sum_of_digits(numbers) :
    # Using absulote value to handle negative numbers
    return sum(int(digit) for digit in str(abs(numbers)))

# Demonstration
test_num = 12345
print(f"The sum of digits of {test_num} is : {sum_of_digits(test_num)}")