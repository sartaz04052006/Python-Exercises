def check_even_odd(number) :
  if number % 2 == 0 :
    return "Even"
  else:
    return "Odd"
# Demonstration
test_num1 = 10
test_num2 = 7
print(f"{test_num1} is {check_even_odd(test_num1)}")
print(f"{test_num2} is {check_even_odd(test_num2)}")

