def suma_liczb(liczby):
    suma=0
    for i in range(len(liczby)):
        suma=suma+liczby[i]
    return suma
n=int(input())
tablica=[]
for i in range (n):
    liczba=int(input())
    tablica.append(liczba)
suma_l=suma_liczb(tablica)
print (suma_l)