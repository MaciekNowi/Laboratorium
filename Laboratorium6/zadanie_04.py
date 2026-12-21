import numpy as np
import math
pomiary=[]
def filtruj_pomiary(pomiary):
    poprawne_petla=[]
    for i in range(n):
        if pomiary[i]>=0.1 and pomiary[i]<=10:
            poprawne_petla.append(pomiary[i])
    return poprawne_petla
def filtruj_pomiary_numpy(pomiary):
    maska=(pomiary >=0.1)&(pomiary<=10.0)
    poprawne_numpy=pomiary[maska]
    return poprawne_numpy
n=int(input())
for i in range(n):
    x=int(input())
    pomiary.append(x)
petla=filtruj_pomiary(pomiary)
nump=filtruj_pomiary_numpy(pomiary)
print(f"Poprawne z pętli: {petla}")
print(f"Poprawne z Numpy: {nump.tolist()}")

