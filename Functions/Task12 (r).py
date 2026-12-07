def remove_duplicates(items):
    """
    Returns a new list containing only unique elements from the original list.
    """
    unique_list = []
    seen = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            unique_list.append(item)
    return unique_list

# Example usage:
test_items = [1, 2, 2, 3, 4, 4, 1, 5]
result_unique = remove_duplicates(test_items)
print(f"Original list: {test_items}")
print(f"List with duplicates removed: {result_unique}")