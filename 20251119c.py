"""
- Write a program that continuously takes a number from the user
- stop taking the number when the saving reaches 0.
- alert the user "You don't have enough money"


"""

saving = 100
while True:
    spending = int(input("how much money did u spend? "))
    saving = saving - spending 
    print(f"You have ${saving} left")
    if saving <= 0:
        print("you don't have enough money")
        break
    else:
        continue
