def print_even_numbers(start, end) :
  """
  Prints all even numbers in the range [start, end] (inclusive).
  """
  # Adjust start if it is odd, to skip unnecessary checks
  current = start if start % 2 == 0 else start + 1

  even_numbers = []
  while current <= end :
    even_numbers.append(str(current))

    print("," .join(even_numbers))

# Example usage :
print("Even numbers from 4 to 15 :")
print_even_numbers(4, 15)

print("\nEven numbers from 11 to 20 :")
print_even_numbers(11, 20)