n=int(input())
liczby=[]
for i in range(n):
    liczby.append(input())
najw=liczby[0]
for i in range(1,len(liczby)):
    x=liczby[i]
    if x>najw:
        najw=x
print(f"Najwieksza: {najw}")