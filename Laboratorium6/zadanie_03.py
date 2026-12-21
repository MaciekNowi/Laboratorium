import math
import numpy as np
def wektor_do_celu(pozycja,cel):
    return cel-pozycja
def odleglosc(pozycja,cel):
    dx=cel[0]-pozycja[0]
    dy=cel[1]-pozycja[1]
    return math.sqrt(dx**2+dy**2)
x=float(input())
y=float(input())
cel_x=float(input())
cel_y=float(input())
pozycja=np.array([x,y],dtype=float)
cel=np.array([cel_x,cel_y], dtype=float)
dlugosc= odleglosc(pozycja,cel)
wektor=wektor_do_celu(pozycja,cel)
print(f"Wektor: {wektor.tolist()}")
print(f"Długość: {dlugosc:.3f}")
