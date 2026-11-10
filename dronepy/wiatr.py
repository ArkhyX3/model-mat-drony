import numba
import numpy as np

@numba.jit(cache=True)
def szybkoscWiatru(x: float, y: float, totald: float, ta: float, wv: np.ndarray | float, yb = 10, alpha = 0.3) -> float:
    if isinstance(wv, float):
        return wv
    else:
        # wv[time, x, distribution]
        sigma, var = wv[int(ta / 3600), int(wv.shape[2] * x / totald)]
        vs = np.random.normal(sigma, var)
        vy = vs * (y / yb) ** alpha
        return vy
