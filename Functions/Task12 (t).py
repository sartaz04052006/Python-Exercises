def count_words(sentence):
    """
    Counts how many times each word appears in a sentence and returns a dictionary.
    """
    # Lowercase and remove basic punctuation for cleaner counting
    cleaned_sentence = "".join(char.lower() for char in sentence if char.isalnum() or char.isspace())
    words = cleaned_sentence.split()
    
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts

# Example usage:
test_sentence = "The quick brown fox jumps over the lazy dog"
word_freq = count_words(test_sentence)
print(f"Word frequencies: {word_freq}")