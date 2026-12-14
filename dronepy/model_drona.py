import numpy as np
from math import pi
from symulacja import symulacjaLotuVel
from symulacja import symulacjaLotuLeap
import matplotlib.pyplot as plt
# ? zagadnienei optymalizacyjne - stły ciąg vs zmienny ciąg ?

# Parametry otoczenia
rho = 1.204     # Gęstość powietrza (0% wet 20C 1atm)
wv = 4.160        # Prędkość wiatru m/s
czasy = []
wiatry = []
predkosci = []
czasy_pred = []
pozycje = []
# Parametry drona
Fc = 350       # Siła ciągu silników drona
v_mode = 0      #liczenie przy pomocy wawa drona
v_drona_kmh = 130
v_drona_ms = v_drona_kmh / 3.6


md = 80        # Masa drona
mb = 15         # Masa skrzynki

Cod = 0.5         # Współczynnik oporu drona
Cob = 0       # Współczynnik oporu skrzynki
Aod = 0.4       # Pole powierzchni czołowej drona
Aob = 0      # Pole powierzchni czołowej skrzynki
#ze skrzydeł
S = 4.5           # Powierzchnia referencyjna skrzydła
Cl = 0.2         # Współczynnik siły nośnej
AR = 7          # Wydłużenie płata
ef = (AR*AR)/S#          # Współczynnik wydajności rozpientości skrzydeł

Cdi = Cl**2 / (pi * AR * ef) # Współczynnik oporów siły nośnej
#print("CDI= " ,Cdi)
# Parametry misji
totald_km = 80
totald = totald_km * 1000  # Odległość m
ta = 0          # Czas bezwzględny rozpoczęcia misji
ts = 1          # Czas startowania
te = 1          # Czas lądowania
y = 300         # m Wysokość AGL

if v_mode == 0:
    # Symulacja lotu
    ough = symulacjaLotuLeap(wv, rho,
                        Cod, Aod, Cob, Aob, Cdi, S,
                        Fc, md, mb,
                        totald, y, ta)
    tl = ough[0]
    wiatry = ough[1]
    czasy = ough[2]
    predkosci = ough[3]
    pozycje = ough[4]
    predkosci = predkosci[:-1]
    czasy_pred = czasy[:-1]
else:
    tl = symulacjaLotuVel(v_drona_ms, wv, rho, totald, y, ta)[0]
if tl < 0:
    raise ValueError("Dron nie doleciał do celu w zadanym maksymalnym czasie!")

# Całkowity czas
t = ts + tl + te

print(f"Całkowity czas: {t}s, czyli około {t/3600} h")
plt.figure(figsize=(10, 5))
plt.plot(czasy, wiatry , marker='o')
plt.ylabel("Prędkość wiatru [m/s]")
plt.xlabel("Czas lotu [s]")
plt.title("Turbulencje")
plt.grid()
plt.figure(figsize=(10, 5))
plt.plot(czasy_pred, predkosci , marker='o')
plt.ylabel("Prędkość drona [m/s]")
plt.xlabel("Czas lotu [s]")
plt.title("Prędkość drona względem wiatru, uwzględniając turbulencje")
plt.grid()
plt.figure(figsize=(10, 5))
plt.plot(czasy, pozycje , marker='o')
plt.ylabel("Dystans przebyty przez drona [m]")
plt.xlabel("Czas lotu [s]")
plt.title("Prędkość drona względem wiatru, uwzględniając turbulencje")
plt.grid()
plt.show()
