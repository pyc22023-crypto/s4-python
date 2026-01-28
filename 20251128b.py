"""
for i in range(3):
	for j in range(3):
		print("#", end="")
	print()

"""
#Output:
###
###
###
"""
"""

# This program prints a matrix of specified number of columns and rows

"""

How many rows? 1
How many columns? 4
* * * *

How many rows? 3
How many columns? 5
* * * * *
* * * * *
* * * * *
"""
rows = int(input("How many rows? "))
columns = int(input("How many columns? "))
for i in range(rows):
	for j in range(columns):
		print("* ", end="")
	print()

