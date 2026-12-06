n=int(input())
znalezione=0
liczby=[]
for i in range(n):
    liczba= int(input())
    liczby.append(liczba)
szukana=int(input())
for i in range(len(liczby)):
    if liczby[i]==szukana:
        print(f"Indeks: {i}")
        znalezione=znalezione+1
if znalezione==0:
    print("Nie znaleziono")