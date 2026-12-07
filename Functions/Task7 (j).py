data = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]

# Display indivitual elements
print("Elements 20 : ", data[0][1])
print("Elements 50 : ", data[1][1])
print("Elements 90 : ", data[2][2])

# Display the second row
print("Second row : ", data[1])

# Display the first column
first_column = [row[0] for row in data]
print("First column : ", first_column)