def ocena(punkty):
    if punkty<50:
        return 2
    if punkty< 70:
        return 3
    if punkty<90:
        return 4
    return 5
for i in range(3):
    imie=input()
    punkty=int(input())
    print (f"{imie} : {ocena(punkty)}")