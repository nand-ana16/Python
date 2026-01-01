#2. Write a program to find the area and circumference of a circle. Use math module. Circumference=2*pi*r Area=pi*r*r where r is the radius of the circle given as input.

import math
r=float(input("Enter the radius of the circle:"))
area=math.pi*r*r
print("Area of the circle:",area)
cir=2*math.pi*r
print("Circumference of the circle:",cir)
