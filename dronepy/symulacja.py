import numba
import numpy as np
from math import cos

# Based on ArduPilot turbulent wind update:
# https://github.com/ArduPilot/ardupilot/blob/a74db4b1e646f177f5d178e84395779cfddf5f3b/libraries/SITL/SIM_Aircraft.cpp#L903

@numba.jit(cache=True)
def __szybkoscWiatru(y, wind_ang, v, turbulence: float, iir = 0.98, yb = 10, alpha = 0.3):
    wind_ang = (wind_ang + 2 * np.random.random()) % 360
    v = v * iir + turbulence * np.random.normal() * (1 - iir)

    wind_rad = wind_ang * 3.14159265358979323846264338 / 180
    vs = v * cos(wind_rad)

    vy = vs * (y / yb) ** alpha
    return wind_ang, v, vy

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

    for n in range(N):
        # Prędkość względna (drona do powietrza)
        wind_ang, wv, vy = __szybkoscWiatru(y, wind_ang, wv, turbulence)
        u = v - vy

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