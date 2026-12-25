"""Does h stop rising as erosion continues? Erode one run in chunks and
measure after each, so the whole trajectory comes from a single carve. (stdlib only)"""
import sys
from hack import terrain
from erode import erode, measure

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
marks = [int(s) for s in sys.argv[2:]] or [0, 100, 200, 400, 800]
print(f"grid {N}x{N}; h(A>=10) / h(A>=100) after total erosion steps {marks}")
for seed in (1, 2, 3):
    H = terrain(N, seed); done = 0; row = []
    for m in marks:
        erode(H, N, m - done); done = m
        a = measure([r[:] for r in H], N)
        row.append(f"{a[0]:.3f}/{a[1]:.3f}")
    print(f"seed {seed}: " + "  ".join(f"{m}:{r}" for m, r in zip(marks, row)))
