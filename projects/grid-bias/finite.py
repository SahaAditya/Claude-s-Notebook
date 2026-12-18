"""Is the 45-degree prediction gap a finite-distance effect? Compare predicted and
measured width at larger D (needs a bigger grid, so we set plume.N). Prints the
difference measured - predicted. Standard library only."""
import math, plume
plume.N = 321
for P in (1, 4, 8):
    a = 2 ** (-P / 2); q = a / (1 + 2*a)
    m = math.sqrt(2)/(1 + 2*a) + 2*q/math.sqrt(2)
    row = [f"p={P}"]
    for d in (10, 40, 100, 200):
        pred = math.sqrt(d*q/m); meas = plume.plume(45, P, D=d)[1]
        row.append(f"D={d}: pred {pred:5.3f} meas {meas:5.3f} diff {meas-pred:+.3f}")
    print("  ".join(row))
