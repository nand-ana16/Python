'''
8. Create a dictionary of 5 student names with their marks. "Anu": 85, "Ravi":
90, "Minu": 75, "Sara": 88, "Tom": 94
a) Display the dictionary
b) Access the value of the key Sara
c) Add a new student "Kiran": 80 to the dictionary and update "Minu" "s marks to 82.
d) Delete "Tom" from the dictionary.
e) Display the names of all students in the dictionary.
f) Print all keys and values separately
g) Sort the dictionary by values in ascending order
h) Sort the dictionary by keys in ascending order
i) Display the student with highest marks.
j) Create another dictionary "Anusha": 85, "Navin": 70, "Libin": 75.
Merge the two dictionaries
'''
student_marks = {

"Anu": 85,

"Ravi": 90,

"Minu": 75,

"Sara": 88,

"Tom": 94
}

print("\nStudent Marks:")

print(student_marks)

print("\nMarks of Sara:", student_marks["Sara"])

student_marks["Kiran"] = 80

student_marks["Minu"] = 82

print("\nAfter adding Kiran and updating Minu:", student_marks)

del student_marks["Tom"]

print("\nAfter deleting Tom:", student_marks)

print("\n Student Names:", list(student_marks.keys()))

print("\n All Keys:", list(student_marks.keys()))

print("All Values:", list(student_marks.values()))

sorted_by_value = dict(sorted(student_marks.items(), key=lambda x: x[1]))

print("\n Sorted by Marks (ascending):", sorted_by_value)

sorted_by_key = dict(sorted(student_marks.items()))

print("\n Sorted by Names (ascending):", sorted_by_key)

highest_student = max(student_marks, key=student_marks.get)

print("\n Student with Highest Marks:", highest_student, "=", student_marks[highest_student])

new_dict={"Anusha": 85, "Navin": 70, "Libin": 75}

student_marks.update(new_dict)

print("\n After merging with new dictionary:", student_marks)
