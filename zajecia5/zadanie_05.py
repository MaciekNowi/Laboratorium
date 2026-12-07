def czy_parzysta(liczba):
    if liczba%2==0:
        return True
    else:
        return False
liczba_1=int(input())
warunek=czy_parzysta(liczba_1)
if warunek==True:
    print("Parzysta")
else:
    print("Nieparzysta")