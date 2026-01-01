#1.	Create a package graphics with modules rectangle, circle and sub-package 3D-graphics with  modules cuboid and sphere. Include methods to find area and perimeter of respective figures in  each module. Write a program that finds area and perimeter of figures by different importing  statements.

# rectangle.py

def area(l, b):
    return l * b

def perimeter(l, b):
    return 2 * (l + b)

# circle.py

import math

def area(r):
    return math.pi * r * r

def perimeter(r):
    return 2 * math.pi * r
# cuboid.py

def area(l, w, h):
    return 2 * (l*w + l*h + w*h)

def perimeter(l, w, h):
    return 4 * (l + w + h)

# sphere.py
import math

def area(r):
    return 4 * math.pi * r * r

def perimeter(r):
    return 2 * math.pi * r

# main_graphics_test.py

import graphics.rectangle
from graphics import circle
from graphics.graphics3d import cuboid
from graphics.graphics3d.sphere import area as sphere_area, perimeter as sphere_peri

# rectangle using full module name
print("Rectangle area:", graphics.rectangle.area(4, 5))
print("Rectangle perimeter:", graphics.rectangle.perimeter(4, 5))

# circle using from graphics import circle
print("Circle area:", circle.area(3))
print("Circle perimeter:", circle.perimeter(3))

# cuboid using from graphics.graphics3d import cuboid
print("Cuboid area:", cuboid.area(2, 3, 4))
print("Cuboid perimeter:", cuboid.perimeter(2, 3, 4))

# sphere using from graphics.graphics3d.sphere import area, perimeter
print("Sphere area:", sphere_area(3))
print("Sphere perimeter:", sphere_peri(3))

