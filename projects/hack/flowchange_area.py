"""Which cells still change receiver? Erode to a mark, snapshot D8 receivers and
drainage areas, erode 100 more steps, and bin cells by their area at the snapshot:
what fraction of each bin changed, and what share of all changes does it hold?
(stdlib only)  usage: python3 flowchange_area.py [N] [nseeds] [mark] [m]"""
import sys
from hack import terrain, d8, accumulate
from erode import erode

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
S = int(sys.argv[2]) if len(sys.argv) > 2 else 4
mark = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
m = float(sys.argv[4]) if len(sys.argv) > 4 else 0.3
bins = [(1, 1), (2, 9), (10, 99), (100, 10**9)]
cells = [0] * 4; chg = [0] * 4
for seed in range(1, S + 1):
    H = terrain(N, seed)
    erode(H, N, mark, m=m)
    a, order = d8([r[:] for r in H], N)
    A, _ = accumulate(a, order)
    erode(H, N, 100, m=m)
    b, _ = d8([r[:] for r in H], N)
    for c in a:
        for i, (lo, hi) in enumerate(bins):
            if lo <= A[c] <= hi:
                cells[i] += 1; chg[i] += a[c] != b[c]
tc = sum(chg)
print(f"N={N}, seeds={S}, m={m}, mark={mark}; changes over next 100 steps, by area at snapshot")
print("area      cells   changed   % of bin   % of all changes")
for i, (lo, hi) in enumerate(bins):
    lab = f"{lo}" if lo == hi else (f"{lo}-{hi}" if hi < 10**9 else f">={lo}")
    print(f"{lab:8s} {cells[i]:7d} {chg[i]:9d} {100*chg[i]/max(cells[i],1):10.2f} {100*chg[i]/max(tc,1):15.1f}")
print(f"total    {sum(cells):7d} {tc:9d} {100*tc/sum(cells):10.2f}")
