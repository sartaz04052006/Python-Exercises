numbers = [10, 20, 30, 20, 40, 10, 50, 30]

seen = set()
duplicates = set()

for num in numbers :
    if num in seen :
        duplicates.add(num)
    else:
        seen.add(num)
print("Duplcate elements : ", list(duplicates))