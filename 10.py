#10. Count the occurrences of each word in a line of text.

text = input("Enter a line of text: ")
words = text.split()
word_count = {}

for word in words:
    word = word.lower() # make it case-insensitive
    word_count[word] = word_count.get(word, 0) + 1
print("Word occurrences:")
for word, count in word_count.items():
    print(word, ":", count)
