# Python — zajęcia 6. Funkcje, math i NumPy w zadaniach robotyki

Na tych zajęciach obliczysz przesunięcie robota i odległość od celu oraz przetworzysz pomiary czujników. Wykorzystasz funkcje, warunki i pętle, a także bibliotekę standardową `math` i pakiet NumPy.

## Przygotowanie

`math` jest częścią Pythona. NumPy musi być zainstalowane w środowisku, w którym uruchamiasz program. Jeśli import NumPy zgłasza `ModuleNotFoundError`, wykonaj w terminalu tego środowiska polecenie `python -m pip install numpy`.

```python
import math
import numpy as np
```

Skrót `np` pozwala wywoływać narzędzia NumPy, np. `np.array()`.

## Po co korzystamy z bibliotek?

Biblioteka udostępnia gotowe funkcje i struktury danych. Dzięki temu w swoim programie możesz skupić się na sposobie rozwiązania zadania, korzystając z istniejących narzędzi do obliczeń.

W robotyce często obliczamy odległość od celu, przeliczamy kąty, dodajemy przesunięcia i przetwarzamy wiele pomiarów. `math` dostarcza funkcje matematyczne dla pojedynczych liczb. NumPy pozwala wygodnie wykonywać obliczenia na wektorach, tablicach pomiarów i macierzach.

| Narzędzie | Co udostępnia | Przykład zastosowania |
|---|---|---|
| `math` | Pierwiastki, funkcje trygonometryczne, stałą pi i konwersje kątów | Odległość dwóch punktów lub przeliczenie kierunku ruchu |
| NumPy | Tablice liczb, operacje na całych tablicach i narzędzia algebry liniowej | Wektor błędu położenia, seria pomiarów, później macierze obrotu |

### Jak czytać wywołania funkcji?

W zapisie `math.sqrt(25)` nazwa przed kropką wskazuje moduł, `sqrt` jest nazwą funkcji, a `25` jej argumentem. Wynikiem jest `5.0`. Możesz przypisać go do zmiennej lub zwrócić ze swojej funkcji.

```python
import math

def dlugosc_wektora(dx, dy):
    return math.sqrt(dx * dx + dy * dy)

print(dlugosc_wektora(3, 4))  # 5.0
```

Import zwykle zapisujemy na początku pliku. Zapis `import numpy as np` nadaje pakietowi NumPy krótki alias `np`. Pozwala to pisać `np.array(...)` zamiast `numpy.array(...)`.

### math — podstawowe operacje

| Wyrażenie | Wynik lub znaczenie |
|---|---|
| `math.sqrt(25)` | `5.0`, pierwiastek kwadratowy |
| `math.pi` | Przybliżenie liczby pi |
| `math.radians(180)` | Pi radianów, czyli około `3.14159` |
| `math.degrees(math.pi)` | `180.0` stopni |
| `math.sin(kat)` | Sinus kąta podanego w radianach |
| `math.cos(kat)` | Cosinus kąta podanego w radianach |
| `math.atan2(dy, dx)` | Kąt kierunku wektora względem dodatniej osi x, w radianach |

Funkcje trygonometryczne `math` przyjmują kąty w radianach. Jeśli masz kąt w stopniach, najpierw użyj `math.radians()`. Dla wektora zerowego kierunek geometryczny jest nieokreślony, więc przed wyznaczaniem kierunku sprawdź jego długość.

```python
import math

kat = math.radians(90)
print(f"Sinus: {math.sin(kat):.3f}")    # Sinus: 1.000
print(f"Cosinus: {math.cos(kat):.3f}")  # Cosinus: 0.000
```

Obliczenia na `float` są przybliżone. Przykładowo cosinus 90 stopni może mieć bardzo małą wartość bliską zeru. Format `:.3f` zaokrągla wynik do wyświetlenia, a `math.isclose()` pozwala porównać liczby z tolerancją.

### NumPy — tablica jako wektor liczb

Podstawową strukturą NumPy jest tablica `ndarray`. W tej lekcji używamy tablic jednowymiarowych. Elementy takiej tablicy mają wspólny typ danych, np. `float`.

```python
import numpy as np

wektor = np.array([3, 4], dtype=float)
print(wektor[0])        # 3.0
print(len(wektor))      # 2
print(wektor.shape)     # (2,) — tablica z jedną osią długości 2
print(wektor.tolist())  # [3.0, 4.0]
```

Po tablicy możesz przechodzić pętlą i odczytywać elementy przez indeksy, tak jak w liście. NumPy pozwala też zapisać wiele obliczeń bez własnej pętli. Dla wektorów o jednakowej długości operacje `+`, `-`, `*` i `/` działają element po elemencie.

```python
import numpy as np

a = np.array([2, 4], dtype=float)
b = np.array([1, 2], dtype=float)
print((a + b).tolist())  # [3.0, 6.0]
print((a - b).tolist())  # [1.0, 2.0]
print((a * b).tolist())  # [2.0, 8.0]
print((a / b).tolist())  # [2.0, 2.0]
print((a * 3).tolist())  # [6.0, 12.0]
```

W ostatniej linii liczba 3 jest stosowana do każdego elementu. To przykład broadcastingu. W tej lekcji wykonuj działania na tablicach o jednakowej długości albo na tablicy i jednej liczbie.

| Operacja | Lista Pythona | Tablica NumPy |
|---|---|---|
| Dodawanie dwóch obiektów | Łączenie list | Dodawanie odpowiadających sobie elementów |
| Mnożenie przez 2 | Powtórzenie zawartości listy | Podwojenie każdego elementu |
| Dopisywanie pomiarów | `append()` | Wygodnie zebrać dane na liście, a potem utworzyć tablicę |

```python
import numpy as np

odczyty = []
for i in range(3):
    odczyty.append(float(input()))
pomiary = np.array(odczyty, dtype=float)
```

### Od pojedynczego pomiaru do zestawu danych

Przy wielu odczytach często potrzebujesz średniej, minimum albo liczby wartości spełniających warunek. NumPy udostępnia m.in. `np.mean()` i `np.min()`. Przed ich użyciem sprawdzaj, czy tablica zawiera dane.

```python
import numpy as np

pomiary = np.array([1.0, 2.0, 3.0], dtype=float)
if len(pomiary) > 0:
    print(float(np.mean(pomiary)))  # 2.0
    print(float(np.min(pomiary)))   # 1.0
```

W kolejnych zadaniach połączysz te narzędzia z własnymi funkcjami. Funkcja opisze konkretną operację, np. obliczenie odległości, a `math` lub NumPy wykona potrzebne obliczenia. W zadaniu 5 szukanie najbliższego pomiaru wykonaj samodzielnie pętlą, zgodnie z poleceniem.

## Przypomnienie — funkcje

Funkcja przyjmuje dane przez parametry i może zwrócić wynik przez `return`. Instrukcja `return` kończy bieżące wywołanie funkcji. W zadaniach obliczeniowych wczytuj dane i wypisuj wyniki poza funkcjami.

```python
def podwoj(liczba):
    return liczba * 2

wynik = podwoj(3)
print(wynik)  # 6
```

## Wstęp teoretyczny — punkty i wektory

Pozycję robota w płaszczyźnie opiszemy dwiema współrzędnymi `[x, y]`. Wektor przesunięcia `[dx, dy]` określa zmianę każdej współrzędnej. Wszystkie pozycje i odległości w zadaniach podajemy w metrach, w jednym wspólnym układzie współrzędnych.

W NumPy utwórz jednowymiarową tablicę za pomocą `np.array()`. Zapis `dtype=float` ustala typ jej elementów.

```python
pozycja = np.array([2, 3], dtype=float)
przesuniecie = np.array([1, -2], dtype=float)
nowa = pozycja + przesuniecie
print(nowa.tolist())  # [3.0, 1.0]
```

Dodawanie dwóch takich tablic dodaje odpowiadające sobie współrzędne. Dla zwykłych list operator `+` łączy listy, np. `[2, 3] + [1, -2]` daje `[2, 3, 1, -2]`. Metoda `.tolist()` zamienia tablicę na listę i przyda się do wypisywania wyników.

### Odległość i biblioteka math

Dla różnicy współrzędnych `dx` i `dy` odległość euklidesowa wynosi pierwiastek z `dx * dx + dy * dy`.

```python
dx = 3
dy = 4
print(math.sqrt(dx * dx + dy * dy))  # 5.0
```

Tę samą długość wektora obliczysz przez `np.linalg.norm(wektor)`.

### Pomiary jako tablica

```python
pomiary = np.array([0.0, 1.2, 12.0, 0.4], dtype=float)
maska = (pomiary >= 0.1) & (pomiary <= 10.0)
poprawne = pomiary[maska]
print(poprawne.tolist())  # [1.2, 0.4]
```

Porównanie tablicy z liczbą daje tablicę wartości logicznych, zwaną maską. Indeksowanie maską wybiera odpowiadające jej elementy. W tym zapisie łącz warunki operatorem `&` i otaczaj każde porównanie nawiasami. Operator `and` służy do łączenia pojedynczych warunków, a nie całych tablic.

W tej lekcji przyjmujemy, że poprawny odczyt czujnika należy do przedziału 0.1–10.0 m włącznie. Jest to założenie ćwiczenia. Do funkcji przekazujemy skończone liczby, bez `NaN` i nieskończoności.

## Zasady wykonywania zadań

Każde zadanie zapisz w osobnym pliku `.py`. Każdą liczbę wczytaj osobnym `input()` bez komunikatu w nawiasach. Współrzędne i pomiary zamieniaj na `float`, a liczbę pomiarów na `int`. Przyjmij dane zgodne z wymaganym typem.

Wyniki będące pojedynczą odległością wypisuj z trzema miejscami po przecinku, np. `print(f"Odległość: {wynik:.3f}")`. Tablice wypisuj przez `.tolist()`. Zapisz definicje wszystkich potrzebnych funkcji w pliku rozwiązania.

## Zadanie 1. Przesunięcie robota

Napisz funkcję `przesun(pozycja, przesuniecie)`, która przyjmuje dwie tablice NumPy o dwóch elementach i zwraca ich sumę jako nową tablicę. Zachowaj zawartość obu argumentów.

Wczytaj kolejno `x`, `y`, `dx`, `dy`. Utwórz tablice, wywołaj funkcję i wypisz nową pozycję. Zapisz rozwiązanie w `zadanie_01.py`.

**Przykładowe wejście**

```text
2
3
1
-2
```

**Przykładowe wyjście**

```text
Pozycja: [3.0, 1.0]
```

## Zadanie 2. Odległość od celu — dwie metody

Napisz funkcję `odleglosc_math(pozycja, cel)`, która oblicza odległość z różnic współrzędnych i `math.sqrt()`. Następnie napisz `odleglosc_numpy(pozycja, cel)` wykorzystującą `np.linalg.norm(cel - pozycja)`.

Wczytaj kolejno `x`, `y`, `cel_x`, `cel_y`. Wywołaj obie funkcje i wypisz wyniki. Zapisz rozwiązanie w `zadanie_02.py`.

**Przykładowe wejście**

```text
0
0
3
4
```

**Przykładowe wyjście**

```text
math: 5.000
NumPy: 5.000
```

Sprawdź też identyczną pozycję i cel oraz punkty z ujemnymi współrzędnymi. Wyniki obliczeń zmiennoprzecinkowych mogą różnić się o drobne błędy zaokrągleń. Do ich porównania możesz użyć `math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)`.

## Zadanie 3. Wektor do celu

Napisz funkcję `wektor_do_celu(pozycja, cel)`, która zwraca tablicę `cel - pozycja`. Wczytaj dane w tej samej kolejności co w zadaniu 2. Wypisz wektor i jego długość. Zapisz rozwiązanie w `zadanie_03.py`.

**Przykładowe wejście**

```text
4
1
1
5
```

**Przykładowe wyjście**

```text
Wektor: [-3.0, 4.0]
Długość: 5.000
```

Wyjaśnij, co oznacza ujemna pierwsza składowa. Sprawdź sytuację, w której robot znajduje się dokładnie w celu.

## Zadanie 4. Poprawne pomiary

Napisz funkcję `filtruj_pomiary(pomiary)`, która zwraca tablicę odczytów z przedziału 0.1–10.0 włącznie, zachowując kolejność i powtórzenia. Najpierw przygotuj wersję z pętlą, listą i konwersją wyniku na tablicę NumPy. Następnie przygotuj funkcję `filtruj_pomiary_numpy(pomiary)` wykorzystującą maskę logiczną. Sprawdź, czy obie zwracają te same wartości.

Wczytaj nieujemne `n`, następnie `n` pomiarów. Wypisz wynik wersji NumPy oraz liczbę poprawnych odczytów. Zapisz rozwiązanie w `zadanie_04.py`.

**Przykładowe wejście**

```text
5
0
0.1
12
2.5
10
```

**Przykładowe wyjście**

```text
Poprawne: [0.1, 2.5, 10.0]
Liczba pomiarów: 3
```

Sprawdź również pustą tablicę oraz przypadek, w którym wszystkie pomiary są poza zakresem.

## Zadanie 5. Najbliższa przeszkoda

Napisz funkcję `indeks_najblizszego(pomiary)`, która za pomocą pętli znajduje najmniejszy poprawny pomiar i zwraca jego indeks w oryginalnej tablicy. Jeśli nie ma poprawnych pomiarów, zwróć `None`. Przy remisie wybierz pierwszy indeks. Nie usuwaj elementów przed wyszukiwaniem, ponieważ zmieniłoby to indeksy czujników.

Wczytaj nieujemne `n` i `n` pomiarów. Jeśli funkcja zwróci indeks, wypisz indeks oraz odległość odczytaną z oryginalnej tablicy. W przeciwnym przypadku wypisz `BRAK DANYCH`. Zapisz rozwiązanie w `zadanie_05.py`.

**Przykładowe wejście**

```text
5
0
2.5
0.4
12
0.4
```

**Przykładowe wyjście**

```text
Czujnik: 2
Odległość: 0.400
```

Do sprawdzenia braku wyniku użyj `indeks is None`. Indeks 0 jest poprawnym wynikiem.

## Zadanie 6. Decyzja na podstawie pomiarów

Napisz funkcję `czy_przeszkoda(poprawne_pomiary, prog)`, która zwraca `True`, jeśli przynajmniej jeden odczyt jest ściśle mniejszy niż próg, albo `False` w przeciwnym przypadku. Przekazuj do niej już przefiltrowaną tablicę.

Wczytaj nieujemne `n`, następnie `n` pomiarów, a na końcu dodatni próg. Przefiltruj dane funkcją z zadania 4. Jeśli tablica poprawnych pomiarów jest pusta, wypisz `BRAK DANYCH`. W pozostałych przypadkach użyj `czy_przeszkoda()` i wypisz `STOP` albo `DROGA WOLNA`. Zapisz rozwiązanie w `zadanie_06.py`.

**Przykładowe wejście**

```text
3
1.2
0.4
12
0.5
```

**Przykładowe wyjście**

```text
STOP
```

Pomiar dokładnie równy progowi nie powoduje `STOP`. Dla pustej tablicy sama funkcja zwraca `False`, dlatego program musi osobno sprawdzić brak danych przed podjęciem decyzji.

## Zadanie 7. Raport robota

Połącz wcześniejsze funkcje w jeden program. Wczytaj kolejno pozycję robota `x`, `y`, współrzędne celu `cel_x`, `cel_y`, nieujemną liczbę pomiarów `n`, następnie `n` odczytów i dodatni próg zatrzymania.

Wypisz wektor do celu, odległość obliczoną przez funkcję z `math`, listę poprawnych pomiarów i decyzję zgodną z zadaniem 6. Do obliczeń na wektorach i filtrowania wykorzystaj NumPy. Zapisz rozwiązanie w `zadanie_07.py`.

**Przykładowe wejście**

```text
1
1
4
5
4
2
0.3
12
1
0.5
```

**Przykładowe wyjście**

```text
Wektor: [3.0, 4.0]
Odległość: 5.000
Poprawne pomiary: [2.0, 0.3, 1.0]
Decyzja: STOP
```

Uruchom program także dla samych niepoprawnych pomiarów, pomiarów powyżej progu i robota znajdującego się już w celu. Wektor i odległość opisują relację do celu, a decyzja w tym zadaniu zależy wyłącznie od pomiarów przeszkód. Komunikat `DROGA WOLNA` oznacza tutaj, że żaden poprawny odczyt nie jest mniejszy od progu.

## Oddanie rozwiązań

1. Umieść wszystkie pliki `.py` w folderze `zajęcia_6`.
2. Dodaj cały folder do swojego repozytorium na GitHubie i sprawdź, czy wszystkie rozwiązania są widoczne.
3. Jeśli repozytorium jest prywatne, udostępnij je prowadzącemu. Wyślij prowadzącemu link do folderu `zajęcia_6` w repozytorium.

## Dokumentacja

- [Python — math](https://docs.python.org/3/library/math.html)
- [NumPy — podstawy](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [NumPy — długość wektora](https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html)
