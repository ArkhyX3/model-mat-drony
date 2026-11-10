import numpy as np
import numba
from math import pi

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
Cl = 1            # Współczynnik siły nośnej
AR = 1          # Wydłużenie płata
ef = 1          # Współczynnik wydajności rozpientości skrzydeł

Cdi = Cl**2 / (pi * AR * ef) # Współczynnik oporów siły nośnej

# Parametry początkowe
t = 0
x = 0
v = 0
a = 0

dt = 1
N = 100_000
for n in range(N):
    # Prędkość względna (drona do powietrza)
    u = v - wv

    # Siły oporu (drona, szkrzynki, siły nośnej)
    Fod = 0.5 * rho * Cod * Aod * u**2
    Fob = 0.5 * rho * Cob * Aob * u**2
    Fol = 0.5 * rho * Cdi * S * u**2

    # Siła wypadkowa
    F = Fc - (Fod + Fob + Fol)

    # Leapfrog
    a = F / (md + mb)
    v += a * dt
    x += v * dt

    if x >= totald:
        t = dt * n
        break