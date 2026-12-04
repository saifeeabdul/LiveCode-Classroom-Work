# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 3 (Constructor in Two Parent Classes)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:32 AM

# Write your Python solution below
class Father:
    def __init__(self,name):
        self.name = name
    def father_name(self):
        print(f"My father name is {self.name}")
class Mother:
    def __init__(self,name):
        self.name = name
    def mother_name(self):
        print(f"My mother name is {self.name}")
class Child(Father,Mother):
    pass
obj1 = Child("Hozefa")
obj2 = Child("Farida")
obj1.father_name()
obj2.mother_name()