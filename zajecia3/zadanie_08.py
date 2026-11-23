n=int(input())
proba=0
poprawne=0
for i in range(1, n+1):
    print(f"Podaj kwadrat liczby {i}")
    proba=0
    while proba<3:
        usr=int(input())
        if usr==i**2:
            print("Poprawna odpowiedz")
            poprawne=poprawne+1
            break
        else:
            print("Niepoprawna odpowiedz")
            proba=proba+1
print(f"Poprawne odpowiedzi: {poprawne}")