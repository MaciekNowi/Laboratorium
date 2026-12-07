# Python — zajęcia 5. Funkcje

Na tych zajęciach napiszesz program z powtarzającymi się fragmentami kodu, a następnie zastąpisz je funkcją. Poznasz parametry, zwracanie wartości przez `return` i wykorzystanie funkcji razem z pętlami oraz listami.

Każde rozwiązanie zapisz w osobnym pliku `.py`. Każda linia wejścia odpowiada jednemu wywołaniu `input()` bez komunikatu w nawiasach. Przyjmij, że użytkownik wpisuje dane odpowiedniego typu. W zadaniu 8 sprawdzaj dodatkowo zakres wyniku.

## Zadanie 1. Ten sam kod trzy razy

Wczytaj imię i liczbę punktów pierwszego studenta, następnie drugiego i trzeciego. Przyjmij, że każdy wynik jest liczbą całkowitą od 0 do 100. Wypisz imię i ocenę każdego studenta zgodnie z tabelą.

| Punkty | Ocena |
|---|---|
| 0–49 | 2 |
| 50–69 | 3 |
| 70–89 | 4 |
| 90–100 | 5 |

Na potrzeby tego ćwiczenia napisz trzy osobne fragmenty kodu — po jednym dla każdego studenta. Użyj `if` i `else`, w razie potrzeby zagnieżdżając warunki. Zapisz rozwiązanie w `zadanie_01.py`.

**Przykładowe wejście**

```text
Ada
52
Jan
75
Ola
95
```

**Przykładowe wyjście**

```text
Ada: 3
Jan: 4
Ola: 5
```

Teraz zmień próg oceny 3 z 50 na 55 punktów. Ocena 2 obejmuje odtąd wyniki 0–54, a ocena 3 wyniki 55–69. Pozostałe progi pozostają zgodne z tabelą. Uruchom program dla tych samych danych — pierwsza linia wyjścia powinna zmienić się na `Ada: 2`.

Policz, w ilu miejscach trzeba było poprawić warunki. Zastanów się, ile takich fragmentów wymagałaby obsługa 30 studentów i jak sprawdzić, czy wszystkie stosują te same zasady.

## Dlaczego funkcje są przydatne?

Funkcja pozwala nadać nazwę operacji i wywoływać ją dla różnych danych. Reguły obliczania oceny zapisujesz raz. Gdy próg się zmieni, poprawiasz go w jednym miejscu. Możesz też sprawdzić działanie funkcji dla kilku wyników bez ponownego wpisywania całego programu.

### Definicja, parametr i wywołanie

```python
def podwoj(liczba):
    return liczba * 2

wynik = podwoj(7)
print(wynik)  # 14
```

- `def` rozpoczyna definicję funkcji.
- `podwoj` to nazwa funkcji.
- `liczba` jest parametrem, który otrzymuje wartość podczas wywołania.
- `podwoj(7)` wywołuje funkcję z argumentem 7.
- `return` kończy bieżące wykonanie funkcji i przekazuje wynik do miejsca wywołania.

Sama definicja nie wykonuje obliczeń. Funkcję trzeba wywołać. Jej blok ma wcięcie o cztery spacje.

### `print()` i `return`

`print()` wyświetla komunikat. `return` przekazuje wartość, którą możesz zapisać w zmiennej, porównać lub wykorzystać w kolejnym obliczeniu.

```python
def pokaz_podwojona(liczba):
    print(liczba * 2)

def oblicz_podwojona(liczba):
    return liczba * 2

pokaz_podwojona(3)          # wypisuje 6
wynik = oblicz_podwojona(3)
print(wynik + 1)           # wypisuje 7
```

Funkcja bez wykonanego `return` zwraca `None`. Gdy zapiszesz `wynik = pokaz_podwojona(3)`, na ekranie pojawi się 6, ale zmienna `wynik` otrzyma `None`.

## Zadanie 2. To samo zadanie z funkcją

Wróć do początkowych progów z tabeli w zadaniu 1. Przenieś obliczanie oceny do funkcji `ocena(punkty)` zwracającej liczbę całkowitą. Możesz wykorzystać poniższą definicję.

```python
def ocena(punkty):
    if punkty < 50:
        return 2
    if punkty < 70:
        return 3
    if punkty < 90:
        return 4
    return 5
```

Każdy wykonany `return` kończy wywołanie funkcji, więc kolejne warunki są sprawdzane tylko wtedy, gdy wcześniejsze nie zwróciły wyniku.

W pętli `for` trzykrotnie wczytaj imię i punkty, wywołaj funkcję i wypisz wynik. Wczytywanie oraz wypisywanie umieść poza funkcją `ocena()`. Dla wejścia z zadania 1 uzyskaj jego początkowe wyjście. Następnie ponownie zmień próg z 50 na 55 i sprawdź, że wystarczy poprawić definicję funkcji. Zapisz rozwiązanie w `zadanie_02.py`.

Dla początkowych progów sprawdź osobno wyniki 49, 50, 69, 70, 89 i 90.

## Zadanie 3. Powitanie

Napisz funkcję `przywitaj(imie)`, która wypisuje powitanie. Poza funkcją wczytaj dwa imiona i wywołaj ją osobno dla każdego z nich. Zapisz rozwiązanie w `zadanie_03.py`.

**Przykładowe wejście**

```text
Ada
Jan
```

**Przykładowe wyjście**

```text
Cześć, Ada!
Cześć, Jan!
```

## Zadanie 4. Kwadrat liczby

Napisz funkcję `kwadrat(liczba)`, która zwraca kwadrat argumentu. Poza funkcją wczytaj liczbę całkowitą, wywołaj funkcję i wypisz zwrócony wynik. Zapisz rozwiązanie w `zadanie_04.py`.

**Przykładowe wejście**

```text
-4
```

**Przykładowe wyjście**

```text
16
```

## Zadanie 5. Parzystość

Napisz funkcję `czy_parzysta(liczba)`, która zwraca `True` dla liczby parzystej i `False` dla nieparzystej. Poza funkcją wczytaj liczbę i wykorzystaj zwróconą wartość w instrukcji `if`, aby wypisać odpowiedni komunikat. Zapisz rozwiązanie w `zadanie_05.py`.

| Przykładowe wejście | Przykładowe wyjście |
|---|---|
| `8` | `Parzysta` |
| `7` | `Nieparzysta` |

Sprawdź również zero i ujemną liczbę parzystą.

## Zadanie 6. Suma listy

Napisz funkcję `suma_liczb(liczby)`, która oblicza sumę elementów listy za pomocą pętli i zwraca wynik. Nie używaj `sum()`. Dla pustej listy funkcja ma zwrócić 0.

Poza funkcją wczytaj nieujemne `n`, następnie `n` liczb całkowitych i zapisz je na liście. Wywołaj funkcję i wypisz wynik. Zapisz rozwiązanie w `zadanie_06.py`.

**Przykładowe wejście**

```text
3
5
-2
8
```

**Przykładowe wyjście**

```text
11
```

## Zadanie 7. Filtrowanie listy

Napisz funkcję `dodatnie(liczby)`, która tworzy i zwraca nową listę zawierającą tylko elementy większe od zera. Zachowaj kolejność i powtórzenia. Lista przekazana jako argument powinna zachować swoją zawartość.

Poza funkcją wczytaj nieujemne `n`, następnie `n` liczb całkowitych. Wypisz oryginalną listę oraz listę zwróconą przez funkcję. Zapisz rozwiązanie w `zadanie_07.py`.

**Przykładowe wejście**

```text
5
-2
4
0
4
7
```

**Przykładowe wyjście**

```text
Oryginalna: [-2, 4, 0, 4, 7]
Dodatnie: [4, 4, 7]
```

Dla `n = 0` obie wypisane listy powinny być puste.

## Zadanie 8. Wczytywanie wyników

Napisz funkcję `wczytaj_wynik()`, która wczytuje liczbę całkowitą. Jeśli liczba jest poza przedziałem 0–100, funkcja wypisuje `Niepoprawny wynik` i ponawia odczyt za pomocą `while`. Gdy otrzyma poprawną wartość, zwraca ją przez `return`.

Poza funkcją wczytaj dodatnią liczbę studentów `n`. W pętli `for` wywołaj funkcję dla każdego studenta i dodaj zwrócony wynik do listy. Wypisz gotową listę. Zapisz rozwiązanie w `zadanie_08.py`.

**Przykładowe wejście**

```text
3
80
-5
40
60
```

**Przykładowe wyjście**

```text
Niepoprawny wynik
Wyniki: [80, 40, 60]
```

## Zadanie 9. Analiza wyników

Rozbuduj rozwiązanie zadania 8 o dwie funkcje.

- `srednia(wyniki)` zwraca średnią elementów niepustej listy. Wykorzystaj w niej funkcję `suma_liczb()` z zadania 6.
- `liczba_zaliczen(wyniki)` zwraca liczbę wyników wynoszących co najmniej 50 punktów.

Definicje potrzebnych funkcji umieść w pliku rozwiązania. Po zebraniu danych wywołaj funkcje i wypisz wyniki poza nimi. Zapisz rozwiązanie w `zadanie_09.py`.

**Przykładowe wejście**

```text
3
80
-5
40
60
```

**Przykładowe wyjście**

```text
Niepoprawny wynik
Wyniki: [80, 40, 60]
Średnia: 60.0
Liczba zaliczeń: 2
```

W zadaniach 4–7 oraz funkcjach obliczeniowych z zadania 9 dane przekazuj przez parametry, a wyniki zwracaj przez `return`. Wywołaj każdą funkcję także dla innych danych, aby sprawdzić, czy działa niezależnie od przykładu.

## Oddanie rozwiązań

1. Umieść wszystkie pliki `.py` z tej lekcji w folderze `zajęcia_5`.
2. Dodaj cały folder do swojego repozytorium na GitHubie i sprawdź, czy wszystkie pliki są widoczne.
3. Jeśli repozytorium jest prywatne, udostępnij je prowadzącemu. Wyślij prowadzącemu link do folderu `zajęcia_5` w repozytorium.
