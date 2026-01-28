
P = 1
for A in range(1,10):
    for B in range(10):
        for C in range(1,10):
            for D in range(10):
                for E in range(10):
                    for F in range(10):
                        for G in range(10):
                            for H in range(10):
                                if len({A,B,C,D,E,F,G,H,P}) == 9:
                                    if A*10+B - C*10+D == E*10+F and E*10+F + G*10+H == P*100 + P*10 + P :
                                        print(f"A = {A},B = {B},C = {C},D = {D},E = {E},F = {F},G = {G},H = {H},P = {P}")
