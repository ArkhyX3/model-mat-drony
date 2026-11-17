import numba
import numpy as np
from wiatr import szybkoscWiatru

@numba.jit(cache=True)
def symulacjaLotu(wv: np.ndarray | float, rho: float,
                  Cod: float, Aod: float, Cob: float, Aob: float, Cdi: float, S: float,
                  Fc: float, md: float, mb: float,
                  totald: float, y: float, ta: float,
                  dt: float = 1, N = 100_000) -> float:
    # Parametry początkowe
    x = 0
    v = 0
    a = 0

    for n in range(N):
        # Prędkość względna (drona do powietrza)
        u = v - szybkoscWiatru(x, y, totald, ta + n*dt, wv)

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
            return dt * n
    return -1