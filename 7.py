#7. Store a list of first names. Display the number of elements in the list. Count the occurrences of 'a' within the list.

names = input("Enter names: ").split()
print("Number of names in the list:", len(names))
count_a = sum(name.lower().count('a') for name in names)
print("Total number of 'a' characters in the list:", count_a)
