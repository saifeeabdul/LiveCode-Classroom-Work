# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Q1. Person Information)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:12 AM

# Write your Python solution below
class Name:
    def get_name(self):

        print("My name is Abdul ")
class Age:
    def get_age(self):
        
        print("my age is 19 ")
class Student(Name,Age):
    pass
obj1 = Student()
obj1.get_name()
obj1.get_age()
