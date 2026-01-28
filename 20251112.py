weight = input("What is your weight?")

 # --------type check----------
try:
    # if there is No error
    weight = float(weight)
    #-----------range check---------
    if weight >= 700 or weight <= 0:
        print("please enter your real weight(within 1 to 699kg).")
    else:
        print(f"Your weight is {weight} kg.")
except:
    #if there is an error
    print("please enter a number.")


    