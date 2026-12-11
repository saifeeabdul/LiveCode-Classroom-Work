# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 10:04 AM

# Write your Python solution below
class Shape:
    def __init__(self,name):
        self.name = name
    def describe(self):
        print(f"this is {self.name}")
class Rectangle(Shape):
    def __init__(self,name,width,height):
        super().__init__(name)
        self.width = width
        self.height = height
    def area(self):
        print(f"Area: {self.width} * {self.height} = {self.width*self.height}")
class Color:
    def __init__(self,color):
        self.color = color
    def get_color(self):
        print(f"The color is {self.color}")
class ColoredRectangle(Rectangle,Color):
    def __init__(self,name,width,height,color):
        Rectangle.__init__(self,name,width,height)
        Color.__init__(self,color)
obj1 = ColoredRectangle("Rectangle",10,15,"Black")
obj1.describe()
obj1.area()
obj1.get_color()

    