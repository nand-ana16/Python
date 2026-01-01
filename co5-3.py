#3.	Read each row from a CSV file with fields roll number, name, age, course and display a list of  strings.

import csv
data = []

f = open("student_co5.csv", "r", newline="")
csvr = csv.reader(f)          # each row returned as a list of strings 

for row in csvr:
    s = ",".join(row)         # convert row list to single string
    data.append(s)

f.close()

print("List of strings from CSV file:")
print(data)
