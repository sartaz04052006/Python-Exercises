student = {
    "name" : "Maher Al Haque",
    "age" : 18,
    "department" : "Biotechnology",
}

# Add CGPA
student["CGPA"] = 3.5

# Update age
student["age"] = 19

# Update department
student["department"] = "Nursing"

# Remove CGPA
del student["CGPA"]

print("Final Dictionary : ", student)