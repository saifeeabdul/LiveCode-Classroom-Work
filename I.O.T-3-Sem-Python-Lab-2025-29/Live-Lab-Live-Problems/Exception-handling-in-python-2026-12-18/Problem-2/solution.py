# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Valid Integer Input (ValueError))
# Score: 1/1 (3/3 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:34 AM

# Write your Python solution below
try:
    age = int(input("enter ur age:"))
    if age > 0:
        print(f"Your age is valid: {age}")
    else:
        print("Enter Valid age")
except ValueError:
    print("Invalid input! Please enter a valid number")
finally:
    ("'Try and except' executed ")
