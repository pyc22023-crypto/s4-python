cnt = 0
for A in range(10):
    for B in range(10):
        for C in range(10):
            if A*100+B*10+C + B*10+C == 600+B*10+6 :
                print(f"A = {A},B = {B},C = {C}")
            else:
                print(cnt,"Not valid...")
            cnt += 1