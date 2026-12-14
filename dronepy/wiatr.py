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

class Wind:
    def __init__(self, wind_ang, v, turbulence, iir = 0.98, yb = 10, alpha = 0.3):
        self.wind_ang = wind_ang
        self.v = v
        self.turbulence = turbulence
        self.iir = iir
        self.yb = yb
        self.alpha = alpha

    def updateWind(self, y) -> float:
        wind_ang, v, vy = __szybkoscWiatru(y, self.wind_ang, self.v, self.turbulence, self.iir, self.yb, self.alpha)
        self.wind_ang = wind_ang
        self.v = v
        return vy


