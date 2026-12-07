def count_vowels(text) :
    vowels = "aeiouAEIOU"
    count = 0
    for char in text :
        if char in vowels :
            count += 1
    return count

# Demonstration
sample_text = "Hello World !"
print(f"The numbers of vowels in'{sample_text}' is : {count_vowels(sample_text)}")