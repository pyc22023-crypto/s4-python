"""
This program reads a list of positive numbers
print the largest and smallest numbers
print the average of all the inputted numbers
"""
"""
1. Revision of Accumulation
2. Find the max and min values WITHOUT USING max() and min()

Enter numbers (input q to stop):
12.7
3.4
8.5
q

Largest: 12.7
Smallest: 3.4
Average: 8.2

"""                                         
sum = 0
cnt = 0
max = 0
min = 0
while True:
    num = input("Enter numbers (input q to stop): ")
    if cnt == 0 :
        min = int(num)
        max = int(num)
    if num == "q":
        break
    else:
        num = int(num)
        sum = sum + num
        cnt += 1
        if num > max:
            max = num
        elif num < min:
            min = num
        
answer = sum / cnt
print(f"Average: {answer}")
print(f"Largest: {max}")
print(f"Smallest: {min}")



