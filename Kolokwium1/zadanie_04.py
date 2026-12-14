n=int(input())
tablica=[]
indeks=[]
for i in range(n):
    x=int(input())
    tablica.append(x)
najmniejsza=tablica[0]
for i in range(len(tablica)):
    if tablica[i]<=najmniejsza:
        najmniejsza=tablica[i]
for i in range(len(tablica)):
    if najmniejsza==tablica[i]:
        indeks.append(i)
print(f"Najmniejsza: {najmniejsza}")
print(f"Indeks: {indeks[0]}")
