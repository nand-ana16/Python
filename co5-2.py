#2.	Read a text file line by line and store it into a list.

f = open("student.txt", "r")
lines = []

for line in f:
    line = line.rstrip("\n")       # remove newline at end
    lines.append(line)

f.close()

print("The lines stored in the list are:")
print(lines)
