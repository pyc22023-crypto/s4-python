
loop = True
while True:
    pyccode = input("please enter your pyccode.")
    if len(pyccode) != 8:            
        print("please enter your real pyccode(8 characters)")
    else:
        print(f"your pyccode is {pyccode}.")
        break # without this , we will enter a dead loop
"""
specifications:
1.presence check : check wether there is an input
2. length check : check wether there sre exactly 8 characters
3. if error is encountered , ask for the pyccode again
"""

