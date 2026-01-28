levels = int(input("How many levels do you want? "))
#for i in range(levels,0,-1):
#    for j in range(i):
#        print("* ", end="")
#    print()

i = levels
while i > 0:
    j = 0
    while j < i:
        print("* ", end="")
        j = j + 1
    print()
    i = i - 1
"""
i = 0
while i < 10:
    print(i)
    i = i + 1

"""





