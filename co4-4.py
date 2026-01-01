#4.	Create a class Rectangle with attributes length and width. Overload < operator to compare area of  two rectangles.

class rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
        
    def area(self):
        return self.length*self.width
        
    #operator overloading for '<' 
    def __lt__(self, other):
        return self.area()<other.area()    
    
print("Enter the measurements of the first rectangle")
l1=int(input("Enter length of the first rectangle:"))
w1=int(input("Enter width of the first rectangle:"))
    
print("Enter the measurements of the second rectangle")
l2=int(input("Enter length of the second rectangle:"))
w2=int(input("Enter width of the second rectangle:"))    

r1=rectangle(l1,w1)
r2=rectangle(l2,w2)

if r1<r2:
    print("Second rectangle is greater than first rectangle")
else:
    print("First rectangle is greater than second rectangle")
    
