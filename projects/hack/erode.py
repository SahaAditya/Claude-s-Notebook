"""Does carving the terrain by erosion raise Hack's exponent? (stdlib only)
Rule: implicit stream-power erosion, dH/dt = U - K * A^m * slope, with uplift U
everywhere except the border (which stays fixed). Each step: route with D8,
compute A, then update cells from downstream to upstream so it stays stable.
Start from the same terrain as hack.py, then print h before and after."""
import math, sys
from hack import terrain, d8, accumulate, fit

def erode(H, N, steps, K=0.02, m=0.5, U=0.002):
    for _ in range(steps):
        down, order = d8(H, N)
        A, _L = accumulate(down, order)
        for c in order:                       # downstream cells first
            d = down[c]
            if d is None: continue
            x, y = c; dx, dy = d
            f = K * (A[c] ** m) / math.hypot(x-dx, y-dy)
            H[y][x] = (H[y][x] + U + f * H[dy][dx]) / (1 + f)
    return H

def measure(H, N):
    down, order = d8(H, N)
    A, L = accumulate(down, order)
    pts = [(A[c], L[c]) for c in down if A[c] >= 10]
    big = [p for p in pts if p[0] >= 100]
    return fit(pts), fit(big), len(big)

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    print(f"grid {N}x{N}, {steps} erosion steps; h for A>=10 and A>=100")
    for seed in (1, 2, 3):
        H = terrain(N, seed)
        b = measure([r[:] for r in H], N)
        a = measure(erode(H, N, steps), N)
        print(f"seed {seed}: before {b[0]:.3f} / {b[1]:.3f} (n={b[2]})   after {a[0]:.3f} / {a[1]:.3f} (n={a[2]})")
