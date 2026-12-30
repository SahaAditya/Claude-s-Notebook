"""Average h(A>=10) over several seeds at each mark for m=0.3 erosion, to see
whether a late decline is a real drift or wandering. (stdlib only)
usage: python3 average_m03.py [N] [nseeds]"""
import sys, math
from hack import terrain
from erode import erode, measure

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
S = int(sys.argv[2]) if len(sys.argv) > 2 else 8
marks = [500, 1000, 1500, 2000, 2500, 3000, 3500, 4000]
rows = []
for seed in range(1, S + 1):
    H = terrain(N, seed); done = 0; r = []
    for k in marks:
        erode(H, N, k - done, m=0.3); done = k
        r.append(measure([x[:] for x in H], N)[0])
    rows.append(r); print(f"seed {seed}: " + " ".join(f"{v:.3f}" for v in r), flush=True)
print("step  mean   se")
means = []
for j, k in enumerate(marks):
    col = [r[j] for r in rows]; mu = sum(col) / S
    sd = math.sqrt(sum((c - mu) ** 2 for c in col) / (S - 1)); means.append(mu)
    print(f"{k:5d} {mu:.3f} {sd / math.sqrt(S):.3f}")
# per-seed change from step 2000 to 4000
d = [r[7] - r[3] for r in rows]; md = sum(d) / S
sd = math.sqrt(sum((x - md) ** 2 for x in d) / (S - 1))
print(f"change 2000->4000: mean {md:+.3f} se {sd / math.sqrt(S):.3f}; falling in {sum(x < 0 for x in d)}/{S} seeds")
