n=int(input())
liczby=[]
suma=0
for i in range(n):
    liczby.append(input())
for i in range(len(liczby)):
    x=int(liczby[i])
    suma=suma + x
print(f"Suma: {suma}")
srednia=suma/n
print(f"Srednia: {srednia}")