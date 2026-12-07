def calculate_average(marks):
    """
    Takes a list of marks and returns the average.
    Returns 0 if the list is empty.
    """
    if not marks:
        return 0
    return sum(marks) / len(marks)

# Example usage:
test_marks = [85, 90, 78, 92, 88]
result_average = calculate_average(test_marks)
print(f"The average of marks {test_marks} is {result_average}")