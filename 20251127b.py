# This program asks the user to guess a random number (between 1 and 100) 
# On each guess, narrow down the range depending on the position of the target.
# if the user's input is out of the range, alert the user
# the user can only have unlimited attempts

"""
(Assume that the target is 58)
1 ~ 100
Make a guess: 70
1 ~ 70
Make a guess: 20
20 ~ 70
Make a guess: 10
Out of range!
20 ~ 70
Make a guess: 50
50 ~ 70
Make a guess: 60
50 ~ 60
Make a guess: 58
Your answer is correct!
"""

import random
randnum = random.randint(1, 100)
print(randnum)
low = 1
high = 100
while True:
    num=int(input("Make a guess:"))
    if num == randnum:
        print("Your answer is correct!")
        break
    elif num <= randnum:
        print(f"{num} ~ {high}")
        low = num
    elif num >= randnum:
        print(f"{low} ~ {num}")
        high = num