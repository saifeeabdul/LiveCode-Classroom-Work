# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Q2. Employee Skills)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:17 AM

# Write your Python solution below
class Programming:
    def python_skill(self):
        print("he knows python")
class Communication:
    def communication_skill(self):
        print("His communication skills are good")
class Developer(Programming,Communication):
    pass
obj1 = Developer()
obj1.python_skill()
obj1.communication_skill()
