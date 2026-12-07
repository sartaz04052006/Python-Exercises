dict1 = {"name": "Alice", "age": 30, "city": "New York"}
dict2 = {"age": 25, "city": "Los Angeles", "country": "USA"}

# Merge using the | operator
merged_dict = dict1 | dict2

# Add a new key
merged_dict["email"] = "alice@example.com"

print("Merged Dictionary : ", merged_dict)