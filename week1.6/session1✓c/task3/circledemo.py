# Week 1.6, Session 1: Task 3
from shapes import Shape, Point, Circle
# Write a program here to create a Circle object and test its
# various features, including inherited methods
# (see README.md for more details)
c1 = Circle(Point(0,0), "red",2.5)
print(c1)
print(f"area = {c1.area()}") 
print(f"perimeter = {c1.perimeter()}")
print("Moving the circle")
c1.set_position(Point(3,1))
print(c1)
print("Changing colour")
c1.set_colour("green")
print(c1)