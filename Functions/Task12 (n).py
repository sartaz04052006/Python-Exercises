def is_palindrome(text):
    # Normalize the string: lowercase and keep only alphanumeric characters
    cleaned_text = "".join(char.lower() for char in text if char.isalnum())
    # Check if the cleaned string reads the same forwards and backwards
    return cleaned_text == cleaned_text[::-1]

# Demonstration
test_strings = ["radar", "Hello", "A man, a plan, a canal: Panama", "race car"]
for s in test_strings:
    print(f"'{s}' is a palindrome? {is_palindrome(s)}")
    