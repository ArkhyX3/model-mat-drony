import numba
import numpy as np
import math
import random
from wiatr import szybkoscWiatru
@numba.jit(cache=True)
def symulacjaLotuLeap(wv: np.ndarray | float, rho: float,
                  Cod: float, Aod: float, Cob: float, Aob: float, Cdi: float, S: float,
                  Fc: float, md: float, mb: float,
                  totald: float, y: float, ta: float,
                  dt: float = 1, N = 100000) -> tuple[float, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    wiatry = np.zeros(N, dtype=np.float64)
    czasy = np.zeros(N, dtype=np.float64)
    predkosci = np.zeros(N, dtype=np.float64)
    pozycje = np.zeros(N, dtype=np.float64)
    print(Fc)
    prev_w = 21.37003
    # Parametry początkowe
    x = 0
    v = 0
    a = 0
    wiatr = -1
    for n in range(N):
        # Prędkość względna (drona do powietrza)
        if prev_w == 21.37:
            wiatr = szybkoscWiatru(x, y, totald, ta + n*dt, wv,0) #5km
            prev_w = wiatr
        else:
            wiatr = szybkoscWiatru(x, y, totald, ta + n*dt, wv, prev_w)
            prev_w = wiatr
        u = v - wiatr
        wiatry[n] = wiatr
        czasy[n] = n * dt
        #print("U: ", u, " V: ", v)
        if math.isnan(u) or math.isinf(u):
            break
        # Siły oporu (drona, szkrzynki, siły nośnej)
        Fod = 0.5 * rho * Cod * Aod * u**2
        Fob = 0.5 * rho * Cob * Aob * u**2
        Fol = 0.5 * rho * Cdi * S * u**2
        # Siła wypadkowa
        F = Fc - (Fod + Fob + Fol)
        #print(" Fc: ", Fc," Fod: ", Fod, " Fob: ", Fob, " Fol: ", Fol, " F: ", F)
        #F = Fc + 0.5 * rho * u**2 (Cod*Aod + Cob * Aob + Cdi * S)
        # Leapfrog
        a = F / (md + mb)
        v = v + a * dt
        predkosci[n] = v
        x = x + v * dt
        pozycje[n] = x
        print("Pass: ", n,", u = ",u , "F = ", F, "a = ", a ," v = ", v, ", x = ", x)


        if x >= totald:
            return dt * n, wiatry, czasy, predkosci, pozycje
    print(x)
    return -1, wiatry, czasy, predkosci, pozycje
def symulacjaLotuVel(v: float,wv: nd.ndarray | float, rho: float, totald: float, y: float, ta: float, dt: float = 1, N = 100000):
    x = 0
    for n in range(N):
        x += (v - random.random()*szybkoscWiatru(x, y, totald, ta + n*dt, wv)) * dt
        if x >= totald:
            return dt * n
    return -1
