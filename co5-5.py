#5.	Using Regular Expression, search for a particular word (given as input) in a text file. Count the  number of occurrences of the word in the file.

import re
filename = "student.txt"
search_word = "Aarav"

f = open(filename, "r")
count = 0

for line in f:
    matches = re.findall(r"\b" + re.escape(search_word) + r"\b",line,flags=re.IGNORECASE)
    count = count + len(matches)

f.close()

print("The word", search_word, "occurs", count, "time(s) in", filename)
