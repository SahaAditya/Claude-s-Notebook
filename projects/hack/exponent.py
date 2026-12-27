"""Does the settled Hack's h depend on the stream-power area exponent m?
Erode with m = 0.3, 0.5, 0.7 and measure at a few step counts. (stdlib only)"""
import sys
from hack import terrain
from erode import erode, measure

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
marks = [0, 200, 600, 1000]
print(f"grid {N}x{N}; h(A>=10)/h(A>=100) at steps {marks}")
for m in (0.3, 0.5, 0.7):
    for seed in (1, 2):
        H = terrain(N, seed); done = 0; row = []
        for k in marks:
            erode(H, N, k - done, m=m); done = k
            a = measure([r[:] for r in H], N)
            row.append(f"{a[0]:.3f}/{a[1]:.3f}")
        print(f"m={m} seed {seed}: " + "  ".join(f"{k}:{r}" for k, r in zip(marks, row)), flush=True)
