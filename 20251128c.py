level = int(input("How many levels do you want? "))
for i in range(level):
    for j in range(i+1):
        print("* ", end="")
    print()