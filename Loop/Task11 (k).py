text = input("Enter a string :")
vowels = 0
vowel_count = "aeiouAEIOU"

for char in text :
    if char in vowel_count :
        vowels += 1
        print(f"The numbers of vowels in the string is : {vowels}")