"""Run m=0.3 erosion for a long time (one seed) and print h at many marks. (stdlib only)"""
import sys
from hack import terrain
from erode import erode, measure

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
marks = [0, 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000]
H = terrain(N, seed); done = 0
print(f"grid {N}x{N} seed {seed} m=0.3; h(A>=10)/h(A>=100)")
for k in marks:
    erode(H, N, k - done, m=0.3); done = k
    a = measure([r[:] for r in H], N)
    print(f"step {k}: {a[0]:.3f}/{a[1]:.3f}", flush=True)
