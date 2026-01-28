"""upper_bound = int(input("Enter an upper bound"))

for i in range(1,upper_bound + 1,2):
    print(i)
		#odd number
"""	


"""
Enter an upper bound: 10
1 3 5 7 9
-----------------------------------------------
Enter an upper bound: 13
1 3 5 7 9 11 13
"""
# % modulo operator , it gets the reminder after division


"""
Clap at 7 until? 40
7
14
17
21
27
28
35
37
"""
upper_bound = int(input("Clap at 7 until?"))

for i in range(0,upper_bound+1):
    #7 appears at the 1th digit
    if i % 10 == 7:
        print(i)
    #7 appears at the 10th digit
    elif int(i / 10) == 7:
        print(i)
    #i is divisable by 7    
    elif i % 7 == 0:
        print(i)

    




