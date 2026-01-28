"""
Calculate the factorial of: 7
The factorial of 7 is 5040.

Calculate the factorial of: 11
The factorial of 11 is 39916800.

Calculate the factorial of: 0
Nope..the input has to be larger than 0.
"""

integer = int(input("Calculate the factorial of:"))
result = 1
for i in range(1,integer+1):
        print(f"{result} = {i} * {result}")
        result = i * result 
print(f"Final result:resu {result}")












