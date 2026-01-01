#2.	Create a class Student with attributes Name and Marks of two subjects, each out of 100. Calculate  the total marks and display it.

class student:
    def __init__(self,name,mark1,mark2):
        self.name=name
        self.mark1=mark1
        self.mark2=mark2
        
    def total(self):
        return self.mark1+self.mark2    
        
name=input("Enter student name:")
mark1=int(input("Enter mark1:"))
mark2=int(input("Enter mark2:"))

#create object
s=student(name,mark1,mark2)
print("Total marks=",s.total())

