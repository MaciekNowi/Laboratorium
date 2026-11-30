# Python — zajęcia 4. Listy i pętle

Na tych zajęciach nauczysz się przechowywać wiele wartości w jednej liście, odczytywać i zmieniać jej elementy oraz przetwarzać je za pomocą pętli.

## Wstęp teoretyczny — listy

Lista to uporządkowany zbiór elementów. Może zawierać powtarzające się wartości. W naszych zadaniach będziemy tworzyć listy liczb całkowitych.

```python
liczby = [4, 7, 2]
pusta_lista = []
```

### Indeksy i zmiana elementów

Indeks określa pozycję elementu. Numerowanie zaczyna się od zera.

| Wyrażenie | Wartość dla listy `[4, 7, 2]` |
|---|---|
| `liczby[0]` | `4` — pierwszy element |
| `liczby[1]` | `7` — drugi element |
| `liczby[2]` | `2` — trzeci element |
| `liczby[-1]` | `2` — ostatni element |
| `len(liczby)` | `3` — liczba elementów |

```python
liczby[1] = 10
print(liczby)  # [4, 10, 2]
```

Dla pustej listy `len()` zwraca 0. Odczyt pierwszego lub ostatniego elementu pustej listy zgłosi błąd. W niepustej liście ostatni nieujemny indeks wynosi `len(liczby) - 1`.

### Dodawanie elementów

Metoda `append()` dodaje jeden element na końcu listy.

```python
liczby = []
liczby.append(5)
liczby.append(-2)
print(liczby)  # [5, -2]
```

Wywołuj `liczby.append(5)` jako osobną instrukcję. Zapis `liczby = liczby.append(5)` przypisze do zmiennej wartość `None`, ponieważ `append()` zmienia listę i zwraca `None`.

### Przechodzenie przez listę

Gdy potrzebujesz wartości elementów, przechodź bezpośrednio przez listę.

```python
liczby = [4, 7, 2]
for liczba in liczby:
    print(liczba)
```

Gdy potrzebujesz indeksów, skorzystaj z `range(len(liczby))`.

```python
for indeks in range(len(liczby)):
    print(indeks, liczby[indeks])
```

## Przypomnienie — wejście, warunki i pętle

`input()` zwraca tekst. Instrukcja `int(input())` wczytuje odpowiedź i zamienia ją na liczbę całkowitą.

`if` wykonuje blok, gdy warunek jest prawdziwy. `else` wykonuje alternatywny blok. Operator `==` porównuje wartości, a `=` przypisuje wartość do zmiennej. Operatory `and` i `or` łączą warunki.

`for` pozwala wykonać blok dla kolejnych wartości. `range(n)` daje wartości od 0 do `n - 1`. `while` powtarza blok, dopóki jego warunek jest prawdziwy. Wcięcia określają, które instrukcje należą do danego bloku.

```python
wynik = int(input())
while wynik < 0:
    wynik = int(input())

if wynik == 0:
    print("Zero")
else:
    print("Liczba dodatnia")
```

Zmienną zbierającą sumę lub liczbę wystąpień ustaw przed pętlą. Aktualizuj ją wewnątrz pętli, a końcowy wynik wypisz po jej zakończeniu.

## Zasady wykonywania zadań

Każde rozwiązanie zapisz w osobnym pliku `.py`. Każdą linię wejścia wczytaj osobnym wywołaniem `input()` bez komunikatu w nawiasach. Przyjmij, że użytkownik wpisuje liczby całkowite. W zadaniu 6 sprawdzaj dodatkowo zakres wyników. Nie używaj funkcji `sum()`, `min()` ani `max()` — sumowanie i szukanie największej wartości wykonaj za pomocą pętli.

## Zadanie 1. Pierwszy i ostatni element

Utwórz listę `liczby = [4, 7, 2, 9]`. Wypisz jej długość, pierwszy i ostatni element. Następnie zmień drugi element na 10 i wypisz całą listę. Zapisz rozwiązanie w `zadanie_01.py`.

**Wejście**

Brak. Użyj listy podanej w treści.

**Wyjście**

```text
Długość: 4
Pierwszy: 4
Ostatni: 9
Lista: [4, 10, 2, 9]
```

## Zadanie 2. Własna lista liczb

Wczytaj nieujemną liczbę całkowitą `n`, a następnie `n` liczb całkowitych. Dodawaj je do początkowo pustej listy za pomocą `append()`. Dopiero po wczytaniu wszystkich danych przejdź przez listę pętlą `for` i wypisz każdy element w osobnej linii. Dla `n = 0` program ma zakończyć się bez wypisywania tekstu. Zapisz rozwiązanie w `zadanie_02.py`.

**Przykładowe wejście**

```text
3
5
-2
8
```

**Przykładowe wyjście**

```text
5
-2
8
```

## Zadanie 3. Suma i średnia

Wczytaj dodatnią liczbę `n`, a następnie `n` liczb całkowitych i zapisz je na liście. W osobnej pętli oblicz sumę jej elementów. Następnie oblicz średnią jako sumę podzieloną przez liczbę elementów. Wypisz sumę i średnią. Zapisz rozwiązanie w `zadanie_03.py`.

**Przykładowe wejście**

```text
4
2
4
6
8
```

**Przykładowe wyjście**

```text
Suma: 20
Średnia: 5.0
```

Sprawdź także listę z jednym elementem oraz listę zawierającą liczby ujemne.

## Zadanie 4. Liczby dodatnie

Wczytaj nieujemną liczbę `n`, a następnie `n` liczb całkowitych i zapisz je na liście. Utwórz drugą listę, do której za pomocą pętli i warunku dodasz wyłącznie liczby większe od zera. Zachowaj ich kolejność i powtórzenia. Wypisz nową listę i liczbę jej elementów. Zapisz rozwiązanie w `zadanie_04.py`.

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
Dodatnie: [4, 4, 7]
Liczba dodatnich: 3
```

Jeżeli nie ma liczb dodatnich, wypisz `Dodatnie: []` oraz `Liczba dodatnich: 0`. Sprawdź również `n = 0`.

## Zadanie 5. Największa liczba

Wczytaj dodatnią liczbę `n`, a następnie `n` liczb całkowitych i zapisz je na liście. Znajdź największą wartość za pomocą pętli `for` i instrukcji `if`. Początkową największą wartość pobierz z pierwszego elementu listy. Zapisz rozwiązanie w `zadanie_05.py`.

**Przykładowe wejście**

```text
4
-8
-3
-10
-5
```

**Przykładowe wyjście**

```text
Największa: -3
```

Sprawdź listę z jednym elementem i listę, w której największa wartość występuje kilka razy. Wyjaśnij, dlaczego początkowa wartość 0 dałaby błędny wynik dla przykładu.

## Zadanie 6. Wyniki studentów

Wczytaj dodatnią liczbę studentów `n`. Dla każdego studenta wczytaj wynik z przedziału od 0 do 100 włącznie. Jeśli wartość jest poza zakresem, wypisz `Niepoprawny wynik` i ponawiaj odczyt dla tego samego studenta. Każdy poprawny wynik dodaj do listy.

Po zebraniu wszystkich wyników przejdź przez listę, oblicz średnią i policz studentów z wynikiem co najmniej 50. Wypisz listę, średnią i liczbę zaliczeń. Użyj `for`, `while` oraz `if`. Zapisz rozwiązanie w `zadanie_06.py`.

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

Sprawdź wyniki 0, 50 i 100 oraz kilka kolejnych błędnych wartości dla jednego studenta.

## Zadanie 7. Wyszukiwanie liczby

Wczytaj nieujemną liczbę `n`, następnie `n` liczb całkowitych i zapisz je na liście. Na końcu wczytaj szukaną liczbę. Za pomocą pętli przejdź przez indeksy listy i wypisz każdy indeks, pod którym występuje szukana wartość. Indeksy numeruj od zera. Jeśli liczba nie występuje na liście, wypisz `Nie znaleziono`. Zapisz rozwiązanie w `zadanie_07.py`.

**Przykładowe wejście A**

```text
5
3
7
3
8
3
3
```

**Przykładowe wyjście A**

```text
Indeks: 0
Indeks: 2
Indeks: 4
```

**Przykładowe wejście B**

```text
2
4
6
9
```

**Przykładowe wyjście B**

```text
Nie znaleziono
```

Komunikat o braku wyniku wypisz dopiero po sprawdzeniu całej listy. Możesz użyć zmiennej logicznej przechowującej informację, czy znaleziono choć jedno wystąpienie. Sprawdź także pustą listę — w tym przypadku po `n = 0` nadal wczytaj szukaną liczbę.

## Oddanie rozwiązań

1. Umieść wszystkie pliki `.py` z tej lekcji w folderze `zajęcia_4`.
2. Dodaj cały folder do swojego repozytorium na GitHubie i sprawdź, czy wszystkie rozwiązania są widoczne.
3. Jeśli repozytorium jest prywatne, udostępnij je prowadzącemu. Wyślij prowadzącemu link do folderu `zajęcia_4` w repozytorium.
