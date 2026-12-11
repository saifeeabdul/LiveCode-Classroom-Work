# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 9:34 AM

# Write your Python solution below
class Shape:
    def describe(self,name):
        print(f"this is {name}")
class Rectangle(Shape):
    def area(self,width,height):
        print(f"Area: {width} * {height} = {width*height}")
class Color:
    def get_color(self,color):
        print(f"The color is {color}")
class ColoredRectangle(Rectangle,Color):
    pass
obj1 = ColoredRectangle()
obj1.describe("Rectangle")
obj1.area(10,15)
obj1.get_color("Black")

    