# Learning Goals:
# 1. Review and consolidate the use of nested for-loop in brute-foce task
# 2. Learn how the complexity of a program vary with execution time
# 3. Acquire the skill needed to read an authentic program in real-life
# 4. Practice ethical hacking and understands the importance of maintaining cybersecurity and data security

import zipfile
import time
start_time = time.time() # the time before execution
# -----------------------------------------------
# this program can unzip 'demo.zip'
# by making changes to this program, try to decrypt 4digit.zip, 6digit.zip using brute-foce attack
# 6letters.zip are all lower case English letters, this is for advanced learners
# hint: use ord() to convert letter to ascii, and chr() to convert ascii to letter
print(chr(123))
filename = "6letters"
for A in range(97,123):
    for B in range(97,123):
        for C in range(97,123):
            for D in range(97,123):
                for E in range(97,123):
                    for F in range(97,123):
                        with zipfile.ZipFile(f"{filename}.zip", "r") as zf:
                            try:
                                zf.extract(f"{filename}.txt", pwd=f"{chr(A)}{chr(B)}{chr(C)}{chr(D)}{chr(E)}{chr(F)}".encode("utf-8"))
                                print(f"{A}{B}{C}{D}{E}{F}")
                            except:
                                print(f"{chr(A)}{chr(B)}{chr(C)}{chr(D)}{chr(E)}{chr(F)}")
                                continue



# -----------------------------------------------
# time lapsed: the time after execution - the time before execution
print("--- %s seconds ---" % (time.time() - start_time))


# Record how much time is required to exhaust all possibilities
# 4digit:1.2097113132476807 seconds 10,000
# 6digit:112.24273610115051 seconds 1,000,000

#time required for every combination : 42 / 1,000,000 = 0.000042
#
# 4letters: 
# Advanced Challenge - Hence, estimate the time required to crack a 16-letter password: 
#