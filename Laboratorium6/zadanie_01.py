import numpy as np
def przesun(pozycja,przesuniecie):
    return pozycja+przesuniecie
x=float(input())
y=float(input())
dx=float(input())
dy=float(input())
pozycja=np.array([x,y], dtype=float)
przesuniecie=np.array([dx,dy],dtype=float)
przesun(pozycja, przesuniecie)
nowa=pozycja+przesuniecie
print(f"Pozycja: {nowa.tolist()}")

