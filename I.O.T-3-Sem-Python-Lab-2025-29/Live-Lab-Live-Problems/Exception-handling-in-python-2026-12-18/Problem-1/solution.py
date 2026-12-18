# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:27 AM

# Write your Python solution below
num1 = int(input("Enter num1:"))
num2 = int(input("Enter num2:"))
try:
    if num1 == 0:
        print("Enter valid Number")
    else:
        print(f"The division is: {num1}/{num2} = {num1 / num2}")
except:
    print("Zero division error:Division by zero")
finally:
    print(" 'Try and except' are completed")