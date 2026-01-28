# This program prints a specified number of fibonacci numbers


"""
How many fibonacci numbers do you want to print? 10
0
1
1
2
3
5
8
13
21
34
"""
number = int(input("How many fibonacci numbers do you want to print? "))
a = 0
b = 1
cnt = 0 
while True:
    print(a)
    cnt += 1
    
    if cnt == number:
        break

    print(b)
    cnt += 1

    if cnt == number:
        break

    a = a + b   #eg 1 = 1 + 0
    b = a + b   #eg 2 = 1 + 1
    

