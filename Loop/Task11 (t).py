list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common_elements = list(set(list1) & set(list2))
for item in list1 :
    if item in list2 :
        common_elements.append(item)

print(f"The common elements between the two lists are : {common_elements}")