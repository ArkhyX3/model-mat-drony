import numba
import numpy as np
guh = True
@numba.jit(cache=True)
def szybkoscWiatru(x: float, y: float, totald: float, ta: float, wv: np.ndarray | float, yb = 10, alpha = 0.3, prev = 0.0) -> float:
    if isinstance(wv, float):
        if guh == False:
            return wv #zawsze będzie
        else:
            return 0.98*prev + 0.02 * wv * np.random.normal(0,1)
    else:
        #wv[time, x, distribution]
        sigma, var = wv[int(ta / 3600), int(wv.shape[2] * x / totald)]
        vs = np.random.normal(sigma, var)
        vy = vs * (y / yb) ** alpha
        return vy
