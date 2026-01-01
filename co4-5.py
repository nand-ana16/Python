#5.	Create a Python program to demonstrate inheritance. Define a parent class Student that stores the  name of a student and display it using a method. Define a child class MCAStudent that inherits  from Student and add an additional data member for the semester. Use the super() function to call  the parent class constructor. Display the student’s name and semester using appropriate  methods. Accept the values through user input.

class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("Name=",self.name)
        
#child class inheriting from parent class 
class MCAstudent(student):
    def __init__(self,name,semester):
    #call parent class constructor using super()
        super().__init__(name)
        self.semester=semester
        
    def showdetails(self):
        self.display()
        print("Semester=",self.semester)
        
#main program
name=input("Enter the student name:")
semester=input("Enter the semester:")
#create the object of child class
s=MCAstudent(name,semester)
print("Student details are:")
s.showdetails()
