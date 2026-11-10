#import numpy as np
from math import pi
from symulacja import symulacjaLotu

# ? zagadnienei optymalizacyjne - stły ciąg vs zmienny ciąg ?

# Parametry otoczenia
rho = 1.204     # Gęstość powietrza (0% wet 20C 1atm)
wv = 4.16       # Prędkość wiatru m/s
totald = 15000  # Odległość m

# Parametry drona
Fc = 1          # Siła ciągu silników drona

md = 1          # Masa drona
mb = 1          # Masa skrzynki

Cod = 1         # Współczynnik oporu drona
Cob = 1         # Współczynnik oporu skrzynki
Aod = 1         # Pole powierzchni czołowej drona
Aob = 1         # Pole powierzchni czołowej skrzynki

S = 1           # Powierzchnia referencyjna skrzydła
Cl = 1          # Współczynnik siły nośnej
AR = 1          # Wydłużenie płata
ef = 1          # Współczynnik wydajności rozpientości skrzydeł

Cdi = Cl**2 / (pi * AR * ef) # Współczynnik oporów siły nośnej

# Parametry misji
ts = 1          # Czas startowania
te = 1          # Czas londowania

# Symulacja lotu
tl = symulacjaLotu(wv, rho, totald,
                   Cod, Aod, Cob, Aob, Cdi, S,
                   Fc, md, mb)
if tl < 0:
    raise ValueError("Dron nie doleciał do celu w zadanej maksymalnym czasie!")

# Całkowity czas
t = ts + tl + te

print(f"Całkowity czas: {t}s")