#import numpy as np
from math import pi
from symulacja import symulacjaLotu

# ? zagadnienei optymalizacyjne - stły ciąg vs zmienny ciąg ?

# Parametry otoczenia
rho = 1.204     # Gęstość powietrza (0% wet 20C 1atm)
wv = 4.16       # Początkowa prędkość wiatru m/s
wind_ang = 0   # Początkowy kierunek wiatru względem drona

# Parametry drona
Fc = 104        # Siła ciągu silników drona

md = 125        # Masa drona
mb = 15         # Masa skrzynki

Cod = 0.062     # Współczynnik oporu drona
Cob = 2.1       # Współczynnik oporu skrzynki
Aod = 1.6       # Pole powierzchni czołowej drona
Aob = 0.2806    # Pole powierzchni czołowej skrzynki

S = 2.8         # Powierzchnia referencyjna skrzydła
Cl = 0.73       # Współczynnik siły nośnej
AR = 17.5       # Wydłużenie płata
ef = 0.97       # Współczynnik wydajności rozpientości skrzydeł

Cdi = Cl**2 / (pi * AR * ef) # Współczynnik oporów siły nośnej

# Parametry misji
totald = 27800  # Odległość m
ts = 60         # Czas startowania
te = 60         # Czas lądowania
y = 300         # m Wysokość AGL

# Symulacja lotu
tl = symulacjaLotu(wind_ang, wv, rho,
                   Cod, Aod, Cob, Aob, Cdi, S,
                   Fc, md, mb,
                   totald, y)
if tl < 0:
    raise ValueError("Dron nie doleciał do celu w zadanym maksymalnym czasie!")

# Całkowity czas
t = ts + tl + te

print(f"Całkowity czas: {t}s")