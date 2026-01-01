#14. Create a string from given string where first and last characters exchanged.


word= input("Enter a word: ")
if len(word) > 1:
    new_word = word[-1] + word[1:-1] + word[0]
else:
    new_word = word
print("Modified word:", new_word)



