numbers = [12, 45, 7, 89, 34, 67, 23]

# Initialize with the first element of the list
largest_num = numbers[0]

# Iterate through the list to find the maximum
for num in numbers :
  if num > largest_num :
    largest_num = num

  print(f"The largest number is : {largest_num}")