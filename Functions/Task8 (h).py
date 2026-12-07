numbers = (10,20,30,40,50)

# Display the orginal data type
print("Orginal data type : ", type(numbers))

# Convert tuple to list
numbers_list = list(numbers)
print("Before conversion : ", numbers_list)

# Convert tuple back to list
numbers_list = tuple(numbers_list)
print("After conversion : ", type(numbers_list))