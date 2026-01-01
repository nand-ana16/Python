#6. Add 'ing' at the end of a given string. If it already ends with 'ing', then add 'ly'

word = input("Enter a word: ")
if word.endswith("ing"):
    word += "ly"
else:
    word += "ing"
print("Modified word:", word)

