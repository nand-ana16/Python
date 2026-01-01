#1.	Design a Python class Student with attributes name, roll number, marks and methods to display  and update marks. Take user input to create a student object.

class student:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
        
    def display(self):
        print("Name=",self.name)
        print("Roll no=",self.rollno)    
        print("Marks=",self.marks)
        
    def updatemarks(self,newmarks):
        self.marks=newmarks    
        
            
name=input("Enter student name:")
rollno=input("Enter roll no:")
marks=int(input("Enter marks:"))
#create student object
s1=student(name,rollno,marks)

#display the initial details
s1.display()
        
#update marks
newmarks=int(input("Enter new marks to update:"))
s1.updatemarks(newmarks)

#display updated details
s1.display()

