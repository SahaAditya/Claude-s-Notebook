"""Predict plume width at 45 degrees from the weights (renewal random walk).
Downhill neighbours: (+1,+1) weight 1, (+1,0) and (0,+1) weight a=2**(-P/2) each.
Per step: along-flow advance is sqrt2 (ahead) or 1/sqrt2 (axis); across-flow is 0 or
+-1/sqrt2. Mean advance m, across variance s2 = 2q*(1/2) = q (q = a/(1+2a)).
Steps differ in length, so use renewal-reward: width**2 = D * s2 / m.
Compare with measured plume(45, P). Standard library only."""
import math
from plume import plume
for P in (1, 2, 4, 8):
    a = 2 ** (-P / 2); q = a / (1 + 2*a)
    m = math.sqrt(2)/(1 + 2*a) + 2*q/math.sqrt(2); s2 = q
    row = [f"p={P}"] + [f"D={d}: pred {math.sqrt(d*s2/m):5.2f} meas {plume(45, P, D=d)[1]:5.2f}" for d in (10, 40, 70)]
    print("  ".join(row))
