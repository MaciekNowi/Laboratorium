import numpy as np
import math
def odleglosc_math(pozycja, cel):
    dx=cel[0]-pozycja[0]
    dy=cel[1]-pozycja[1]
    return math.sqrt(dx**2+dy**2)
def odleglosc_numpy(pozycja,cel):
    return float(np.linalg.norm(cel-pozycja))
x=float(input())
y=float(input())
cel_x=float(input())
cel_y=float(input())
pozycja=np.array([x,y], dtype=float)
cel=np.array([cel_x, cel_y], dtype=float)
wynik_math=odleglosc_math(pozycja, cel)
wynik_numpy=odleglosc_numpy(pozycja,cel)
print(f"Math: {wynik_math:.3f}")
print(f"Numpy: {wynik_numpy:.3f}")

