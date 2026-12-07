sentence = input("Enter a sentence: ")

print("Length :", len(sentence))

if len(sentence) > 0:
    print("First character :", sentence[0])
    print("Last character :", sentence[-1])
else:
    print("The sentence is empty.")

    print("Number of spaces:", sentence.count(""))