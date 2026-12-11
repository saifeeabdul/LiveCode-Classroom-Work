# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Smart Device Hierarchy (Multilevel + Multiple))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 9:15 AM

# Write your Python solution below
class Device:
    def power_on(self):
        print("Device is on")
class Phone(Device):
    def call(self):
        print("Making a call")
class FitnessTracker:
    def track_steps(steps):
        print("Counting Steps")
class SmartWatch(Phone,FitnessTracker):
    def show_time(self):
        print("SHowing time")
obj1 = SmartWatch()
obj1.power_on()
obj1.call()
obj1.track_steps()
obj1.show_time()
