import numba
import numpy as np
from wiatr import Wind

@numba.jit(cache=True)
def symulacjaLotu(wind_ang: float, wv: float, turbulence: float, rho: float,
                  Cod: float, Aod: float, Cob: float, Aob: float, Cdi: float, S: float,
                  Fc: float, md: float, mb: float,
                  totald: float, y: float,
                  dt: float = 1, N = 100_000) -> float:
    # Parametry początkowe
    x = 0
    v = 0
    a = 0

    # Inicjalizacja wiatru
    wind = Wind(wind_ang, wv, turbulence)

    for n in range(N):
        # Prędkość względna (drona do powietrza)
        u = v - wind.updateWind(y)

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