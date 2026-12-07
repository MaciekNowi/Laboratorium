def dodatnie(liczby):
    na_plusie=[]
    for i in range(len(liczby)):
        pytanie=liczby[i]
        if pytanie>0:
            na_plusie.append(pytanie)
    return na_plusie

n=int(input())
oryginalna=[]
for i in range (n):
    liczba=int(input())
    oryginalna.append(liczba)
filtracja=dodatnie(oryginalna)
print(f"Oryginalna {oryginalna}")
print(f"Dodatnia: {filtracja}")