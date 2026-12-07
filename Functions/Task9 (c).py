student = {
    "name" : "Sreeporna Bhattacharjo",
    "age" : 17,
    "department" : "BBA"
}

# Display all the keys
print("All the keys : ", student.keys())

# Display all the values
print("All the values : ", student.values())

# Display key-value pairs
print("All the key-value pairs : ", student.items())

# Retrieve CGPA or a default message
print("CGPA : ", student.get("CGPA", "CGPA not found in the dictionary"))