#pyccode = input("please enter your pyccode.")
#print(pyccode)

# 'in' sytax
#if "pyc" in pyccode:
    #print("good!")

#print(pyccode[0:3])


"""
Write a program that takes a pyccode and performs the following checks
and output corresponding error messages.
- presence
- length
- format

"""

while True:
    pyccode = input("please enter your pyccode.")
    is_valid = True
    if len(pyccode) == 0:
        print("Please input your pyccode!")
        is_valid = False
    elif len(pyccode) != 8:            
        print("please enter your real pyccode(8 characters)")
        is_valid = False
    elif pyccode[0:3] != "pyc":
        print("please enter your real pyccode(with pyc)")
        is_valid = False
    if is_valid == False :
        continue
    else:  
        print(f"your pyccode is {pyccode}.")
        break











