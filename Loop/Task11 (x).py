num_str = "12345"
digit_sum = 0

for char in num_str :
    digit_sum += int(char)

print(f"The sum of the digit of {num_str} is {digit_sum}")