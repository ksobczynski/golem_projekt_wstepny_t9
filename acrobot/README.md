# ACROBOT

## INTRO

Do problemu Acrobota początkowo użyłem parametrów takich samych (lub zbliżonych) 
co w [pracy naukowej na temat NEAT](https://nn.cs.utexas.edu/downloads/papers/stanley.ec02.pdf). 
W następnych próbach pojawią się moje eksperymenty z parametrami.


### Próba 1
#### Parametry
Z Najważniejszych parametrów:
 - Funkcja aktywacji - tanh
 - Populacja na starcie - 100
 - Próg sukcesu - (-100)
 - Ukryte węzły - 0
 - feed_forward - Tak
 - Początkowe połączenie - Pełna Sieć
 - Waga Wartości brakujących genów - 1
 - Waga Wartości różniących się genów - 0.5
 - Współczynnik przynależności ($\delta_t$) - 3
 - Niezmieniane jednostki (per gautnek) - 2
 - Minimalna wielkość gatunku - 2

Prawdopodobieństwa:
1. Struktura:
- Dodanie połączenia - 50%
- Usunięcie połączenia - 50%
- Dodanie Neuronu - 20%
- Usunięcie Neuronu - 20%
2. Wagi
- Szansa na mutację - 80% (70% dla biasu)
- Szansa na nową wagę - 10%
- Moc mutacji - 0.5

#### Wyniki 
- Potrzebnych Generacji - 0 lub 1
- Fitness najlepszej sieci - od -87 do -75
![img.png](md files/proba1.png)
#### Wnioski
Osiągneliśmy zbieżność i zajęło nam to zero ewolucji topologii. Spróbujmy zmusić model do generacji dodatkowych warstw niewidzialnych.

### Próba 2
#### Parametry
Z Najważniejszych parametrów:
 - Funkcja aktywacji - tanh
 - [ZMIANA] Populacja na starcie - 10 
 - [ZMIANA] Próg sukcesu - (-70)
 - Ukryte węzły - 1
 - feed_forward - Tak
 - Początkowe połączenie - Pełna Sieć
 - Waga Wartości brakujących genów - 1
 - Waga Wartości różniących się genów - 0.5
 - Współczynnik przynależności ($\delta_t$) - 3
 - Niezmieniane jednostki (per gautnek) - 2
 - Minimalna wielkość gatunku - 2

Prawdopodobieństwa:
1. Struktura:
- Dodanie połączenia - 50%
- Usunięcie połączenia - 50%
- Dodanie Neuronu - 20%
- Usunięcie Neuronu - 20%
2. Wagi
- Szansa na mutację - 80% (70% dla biasu)
- Szansa na nową wagę - 10%
- Moc mutacji - 0.5

#### Wyniki 
- Potrzebnych Generacji - 2-10
- Fitness najlepszej sieci - od -70 do -65
![proba2.png](md files/proba2.png)
#### Wnioski
Mamy warstwę schowaną w niemal każdej symulacji. Osiągamy fitness level -70 do -65.
Spróbujmy uzyskać sieć bez warstwy ukrytej przy pozostawieniu poziomu fitnessu. Zmniejszmy stopień 
mutacji i zwiększmy liczbę sieci na start 

### Próba 3
#### Parametry
Z Najważniejszych parametrów:
 - Funkcja aktywacji - tanh
 - [ZMIANA] Populacja na starcie - 50
 - [ZMIANA] Próg sukcesu - (-70)
 - Ukryte węzły - 0
 - feed_forward - Tak
 - Początkowe połączenie - Pełna Sieć
 - Waga Wartości brakujących genów - 1
 - Waga Wartości różniących się genów - 0.5
 - Współczynnik przynależności ($\delta_t$) - 3
 - Niezmieniane jednostki (per gautnek) - 2
 - Minimalna wielkość gatunku - 2

Prawdopodobieństwa:
1. Struktura:
- [ZMIANA] Dodanie połączenia - 20%
- Usunięcie połączenia - 50%
- [ZMIANA] Dodanie Neuronu - 10%
- Usunięcie Neuronu - 20%
2. Wagi
- Szansa na mutację - 80% (70% dla biasu)
- [ZMIANA] Szansa na nową wagę - 5%
- [ZMIANA] Moc mutacji - 0.3

#### Wyniki 
- Potrzebnych Generacji - 0-3
- Fitness najlepszej sieci - od -70 do -65
![proba3.png](md files/proba3.png)
#### Wnioski
Mamy sukces. Spróbujmy teraz uzyskać jak najlepszy fitness

### Próba 4
#### Parametry
Z Najważniejszych parametrów:
 - Funkcja aktywacji - tanh
 - [ZMIANA] Populacja na starcie - 100
 - [ZMIANA] Próg sukcesu - (-60)
 - Ukryte węzły - 0
 - feed_forward - Tak
 - Początkowe połączenie - Pełna Sieć
 - Waga Wartości brakujących genów - 1
 - Waga Wartości różniących się genów - 0.5
 - Współczynnik przynależności ($\delta_t$) - 3
 - Niezmieniane jednostki (per gautnek) - 2
 - Minimalna wielkość gatunku - 2

Prawdopodobieństwa:
1. Struktura:
- [ZMIANA] Dodanie połączenia - 50%
- Usunięcie połączenia - 50%
- Dodanie Neuronu - 20%
- Usunięcie Neuronu - 20%
2. Wagi
- Szansa na mutację - 80% (70% dla biasu)
- Szansa na nową wagę - 10%
- Moc mutacji - 0.5

#### Wyniki 
- Potrzebnych Generacji - 20+
- Fitness najlepszej sieci - -60
![proba4.png](md files/proba4.png)
#### Wnioski
Otrzymujemy dość dziwną topologię, ale skuteczną. Nie mamy też ukrytej warstwy.

