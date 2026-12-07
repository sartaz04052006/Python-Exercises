def add_numbers(*args) :
  """
  Accepts any number of arguments and returns their sum.
  """
  return sum(args)

# Example usage :
result_multiple = add_numbers(1, 2, 3, 4, 5, 10)
print(f"The sum of (1, 2, 3, 4, 5, 10) is : {result_multiple}")

# Example with no arguments :
result_empty = add_numbers()
print(f"The sum of no arguments is : {result_empty}")