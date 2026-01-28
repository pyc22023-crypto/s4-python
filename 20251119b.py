# Challenge:
"""
- Make a program that takes two integer inputs (start, end)
- calculate the result of start + (start + 1) + ... + end
"""

number = int(input("enter first integer: "))
number2 = int(input("enter second integer: "))
result = 0
for i in range(number,number2+1):
    result = i + result
    # accumulation
print(f"the result is {result}")