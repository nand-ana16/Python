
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

