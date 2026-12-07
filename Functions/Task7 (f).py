numbers = [10, 20, 30, 40,50,70]

# Ascending order
ascending = sorted(numbers)
print("Ascending : ", ascending)

# Descending order
descending = sorted(numbers , reverse = True)
print("Descending : ", descending)

# Creat a copy of the list original list
copied_list = numbers.copy()
print("Copied List : ", copied_list)

# Reverse the copied list
copied_list.reverse()
print("Reversed copy : ", copied_list)