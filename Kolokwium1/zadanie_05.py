n=int(input())
wyniki=[]
mniejsze=[]
suma=0
for i in range(n):
    student=int(input())
    while student <0 or student>100:
        print("Niepoprawny wynik")
        student=int(input())
    else:
        wyniki.append(student)
p=int(input())
for i in range(len(wyniki)):
    if wyniki[i]<p:
        suma += wyniki[i]
        mniejsze.append(wyniki[i])
print(f"Wyniki: {wyniki}")
print(f"Poniżej progu: {len(mniejsze)}")
print(f"Suma poniżej progu: {suma}")