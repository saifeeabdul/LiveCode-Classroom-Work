# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 4 (Employee Information System)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 10:08 AM

# Write your Python solution below
class Personalinfo:
    def __init__(self,name,age):
       self.name = name
       self.age = age
class Professionalinfo:
    def __init__(self,employee_id,department):
        self.employee_id = employee_id
        self.department = department
class Employee(Personalinfo,Professionalinfo):
    def __init__(self,name,age,employee_id,department):
        Personalinfo.__init__(self,name,age)
        Professionalinfo.__init__(self,employee_id,department)
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Employee_id:",self.employee_id)
        print("Department:",self.department)   
obj1 = Employee("Rahul",20,1001,"Web Developer")
obj1.display()
