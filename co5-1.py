#1.	Create a file named student.txt and store student details such as roll number, name, and age.

f = open("student.txt", "w")

f.write("Roll no,Name,Age\n")
f.write("101,Aarav,18\n")
f.write("102,Diya,19\n")
f.write("103,Rohan,18\n")
f.write("104,Meera,20\n")
f.write("105,Ankit,19\n")

f.close()

print("student.txt created with student details")
