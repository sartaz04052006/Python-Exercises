text = input("Enter a string : ")
character = input("Enter a character : ")

if len(character) ==1:
    count = text.lower().count(character.lower())
    print("Character count : ", count) 
else:
    print("Please enter exactly one character.")
