# This program determines whether an inputted number is prime number or not
# P.S. A prime number is a whole number greater than 1 that has only two factors: 1 and itself.

"""
Input an integer to test for its primality: 5
Prime
-----------------------------------------------------
Input an integer to test for its primality: 8
Not Prime
-----------------------------------------------------
Input an integer to test for its primality: 47
Prime
-----------------------------------------------------
Input an integer to test for its primality: -5
Error. You can only input a natural number that is greater than 1.
-----------------------------------------------------
"""


num = int(input("Input an integer to test for its primality: "))
is_prime = True
if num < 1 :
    print("Error. You can only input a natural number that is greater than 1.")
else:
    for i in range(2,int(num//2)):
    # num % (num - 1) == 0
        if num % i == 0:
            is_prime = False
            break
    if is_prime == False:
        print("Not Prime")
    else:
        print("Prime")
        








