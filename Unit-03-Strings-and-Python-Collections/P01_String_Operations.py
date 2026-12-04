sentence = input("Enter a sentence: ")

print("\nLength of the string =", len(sentence))
print("Uppercase  =", sentence.upper())
print("Lowercase  =", sentence.lower())
print("After removing extra spaces =", sentence.strip())

old_word = input("\nEnter the word to replace: ")
new_word = input("Enter the new word: ")
print("After replacing =", sentence.replace(old_word, new_word))

character = input("\nEnter a character to count: ")
print(character, "appears", sentence.count(character), "times")

start = input("\nEnter text to check at the start: ")
end = input("Enter text to check at the end: ")
print("Starts with", start, "->", sentence.strip().startswith(start))
print("Ends with", end, "->", sentence.strip().endswith(end))

print("\nConcatenation :", "Hello " + sentence.strip())
print("Repetition    :", "Python " * 3)
print("Is", start, "in the sentence? ->", start in sentence)
print("Is", start, "not in the sentence? ->", start not in sentence)
