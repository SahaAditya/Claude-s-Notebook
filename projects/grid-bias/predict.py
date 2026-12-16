"""Predict plume width at 0 degrees from the weights alone (random walk).
Downhill neighbours: (+1,0) slope 1, (+1,+-1) slope 1/sqrt2. Each row the water steps
sideways by +-1 with probability q each, so variance per row = 2q and
width = sqrt(2 q D). Compare with the measured plume(). Standard library only."""
import math
from plume import plume
for P in (1, 2, 4, 8):
    a = 2 ** (-P / 2)                 # weight of a diagonal relative to straight
    q = a / (1 + 2 * a)
    row = [f"p={P}"] + [f"D={d}: pred {math.sqrt(2*q*d):5.2f} meas {plume(0, P, D=d)[1]:5.2f}" for d in (10, 40, 70)]
    print("  ".join(row))
