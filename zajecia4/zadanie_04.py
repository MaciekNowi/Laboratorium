n=int(input())
liczby=[]
dodatnie=[]
x=0
for i in range(n):
    liczby.append(input())
for i in range(len(liczby)):
    x=int(liczby[i])
    if x>0:
        dodatnie.append(x)
print(f"Dodatnie {dodatnie}")
print(f"Liczba dodatnich {len(dodatnie)}")