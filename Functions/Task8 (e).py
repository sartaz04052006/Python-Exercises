numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# Convert tuple to list
numbers_list = list(numbers)

# Change 5 to 50
numbers_list[4] = 50

# Convert list back to the tuple
numbers = tuple(numbers_list)

print("Final tuple : ", numbers)