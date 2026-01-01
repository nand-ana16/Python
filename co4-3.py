#3.	Create a Python class named Student with two data members representing marks in two subjects  (each out of 100). Define a method to display the total marks of a student. Use operator  overloading (+) to add the total marks of two Student objects and display the combined  total. Accept marks as user input.


class student:
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2
    def total(self):
        return self.m1+self.m2

    #operator overloading for '+'
    def __add__(self,other):
        total1=self.total()
        total2=other.total()
        return total1+total2
        
#main program    
print("Enter marks of the first student")            
m11=int(input("Marks for first subject:"))
m12=int(input("Marks for the second subject:"))

print("Enter marks of the second student")            
m21=int(input("Marks for first subject:"))
m22=int(input("Marks for the second subject:"))

s1=student(m11,m12)
s2=student(m21,m22)

#calculate individual totals
print("Total marks of student1=",s1.total())
print("Total marks of student2=",s2.total())

#using overloaded '+' operator
ctotal=s1+s2
print("Combined total of both students=",ctotal)

