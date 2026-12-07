word = input("Enter a word : ")

if word.lower() == word.lower()[::-1] :
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")