# This program asks the user to guess a random number (between 1 and 100) 
# On each guess, tell the user whether the actual number is larger than or smaller than the
# the user can only have 7 attempts
# After 7 attempts, please print "gameover", "gg" or whatever you like to tell the user the game has ended.

"""
Guess the integer:  101
Your answer is too large, you still have 6 attempts.
Guess the integer:  90
Your answer is too small, you still have 5 attempts.
Guess the integer:  95
Your answer is too large, you still have 4 attempts.
Guess the integer:  92
Your answer is too large, you still have 3 attempts.
Guess the integer:  91
Your answer is correct!
"""
# import: to include some features that doesn't exist originally
import random
randnum = random.randint(1, 100)
print(randnum)
times = 7
while True:
    num = int(input("Guess the integer: "))
    if num > randnum:
        print(f"Your answer is too large, you still have {times} attempts.")
    elif num < randnum:
        print(f"Your answer is too small, you still have {times} attempts.")
    elif num == randnum:
        print("Your answer is correct!")
        break
    times = times - 1
    if times < 0:
        print("Gameover")
        break