# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 4 (Q.4 Constructor Overriding)
# Score: 1/1 (2/2 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 10:12 AM

# Write your Python solution below
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def details(self):
        print(f"the name is {self.name}")
        print(f"The age is {self.age}")
class Student(Person):
    pass
obj1 = Student("Abdul",19)
obj1.details()

