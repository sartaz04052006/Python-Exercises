def find_largest(numbers):
    """
    Finds the largest element in a list of numbers without using max().
    """
    if not numbers:
        return None
    
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    return largest

# Example usage:
test_list = [12, 45, 2, 8, 99, 54]
result_largest = find_largest(test_list)
print(f"The largest number in {test_list} is {result_largest}")