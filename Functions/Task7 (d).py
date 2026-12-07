numbers = [15, 25, 35,45, 55]

# Add 65
numbers.append(65)

# Extend the list
numbers.extend([75,  85])

# Remove the last element
numbers.pop()

# Maximum and Minimum
print("Maximum :",max(numbers))
print("Minimum :", min(numbers))

# Sum of all element
print("Sum :", sum(numbers))

print("Final List :", numbers)