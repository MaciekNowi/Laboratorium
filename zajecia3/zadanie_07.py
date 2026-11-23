n=int(input())
suma=0
a=0
for i in range(n):
    wynik=int(input())
    while wynik<0 or wynik>100:
        print("niepoprawny wynik")
        wynik=int(input())
    suma=suma+wynik
print(f"Suma: {suma}")