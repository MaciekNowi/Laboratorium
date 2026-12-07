def wczytaj_wynik():
    wynik=int(input())
    while wynik<0 or wynik>100:
        print("Niepoprawny wynik")
        wynik=int(input())
    return wynik
def suma_liczb(liczby):
    suma=0
    for i in range(len(liczby)):
        suma=suma+liczby[i]
    return suma
def liczba_zal(wynik):
    licznik=0
    for i in range(len(wynik)):
        if wynik[i]>=50:
            licznik=licznik+1
    return licznik
n=int(input())
wyniki=[]
for i in range(n):
    liczba=wczytaj_wynik()
    wyniki.append(liczba)
print(wyniki)
srednia=suma_liczb(wyniki)/n
print(f"Średnia: {srednia}")
zaliczenia=liczba_zal(wyniki)
print(f"Liczba zaliczeń: {zaliczenia}")