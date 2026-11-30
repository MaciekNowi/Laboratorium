n=int(input())
liczby=[]
suma=0
srednia=0
zal=0
for i in range(n):
    wynik=int(input())
    while wynik<0 or wynik>100:
        print("nIEPOPRAWNY WYNIK")
        wynik = int(input())
    liczby.append(wynik)
for i in range(n):
    suma=suma+int(liczby[i])
    if liczby[i]>50:
        zal=zal+1
srednia=suma/n
print(f"wyniki: {liczby}")
print(f"średnia: {srednia}")
print(f"Zaliczenia: {zal}")