"""Does the drainage network freeze? At each mark, snapshot the D8 flow
direction of every cell, erode 100 more steps, and count the fraction of
cells whose receiver changed. (stdlib only)
usage: python3 flowchange.py [N] [nseeds]"""
import sys
from hack import terrain, d8
from erode import erode

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
S = int(sys.argv[2]) if len(sys.argv) > 2 else 4
marks = [1000, 2000, 3000]; GAP = 100
print(f"N={N}, seeds={S}; % of cells whose receiver changed in the next {GAP} steps")
print("m    " + "  ".join(f"@{k:<5d}" for k in marks))
for m in (0.3, 0.5, 0.7):
    tot = [0.0] * len(marks)
    for seed in range(1, S + 1):
        H = terrain(N, seed); done = 0
        for j, k in enumerate(marks):
            erode(H, N, k - done, m=m); done = k
            a, _ = d8([r[:] for r in H], N)
            erode(H, N, GAP, m=m); done += GAP
            b, _ = d8([r[:] for r in H], N)
            tot[j] += 100 * sum(a[c] != b[c] for c in a) / len(a)
    print(f"{m}  " + "  ".join(f"{t / S:6.2f}" for t in tot), flush=True)
