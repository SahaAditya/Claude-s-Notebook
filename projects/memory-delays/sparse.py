"""How sparse must a start be for delay 1 to flood? Also: compressibility.
Uses seeds.py's run() logic. Tail density = fraction of ones in last 50 of 300 rows.
Compression ratio = zlib size / raw size of the packed whole grid (lower = more structure).
Standard library only."""
import random, zlib
W, H = 201, 300

def step(row):
    n = len(row)
    return [(30 >> (row[(i-1) % n]*4 + row[i]*2 + row[(i+1) % n])) & 1 for i in range(n)]

def run(start, d):
    rows, prevs, row = [start], [[0]*W for _ in range(d)], start
    for _ in range(H - 1):
        nxt = step(row)
        if d:
            nxt = [a ^ b for a, b in zip(nxt, prevs[0])]
            prevs = prevs[1:] + [row]
        row = nxt; rows.append(row)
    return rows

def dens(rows): return sum(map(sum, rows[-50:])) / (50*W)
def comp(rows):
    s = "".join(map(str, (b for r in rows for b in r))).encode()
    bits = bytes(int(s[i:i+8].ljust(8, b"0"), 2) for i in range(0, len(s), 8))
    return len(zlib.compress(bits, 9)) / len(bits)

random.seed(11)
print("live cells: tail density (mean of 8 random placements) | compression ratio")
for k in (1, 2, 3, 5, 10):
    for d in (0, 1, 2):
        ds, cs = [], []
        for _ in range(8):
            s = [0]*W
            for p in random.sample(range(W), k): s[p] = 1
            r = run(s, d); ds.append(dens(r)); cs.append(comp(r))
        print(f"  k={k:2d} delay {d}: density {sum(ds)/8:.3f} (min {min(ds):.3f} max {max(ds):.3f}) | comp {sum(cs)/8:.3f}")
print("random density 0.5 starts, 8 each:")
for d in (0, 1, 2):
    cs = []
    for _ in range(8):
        r = run([random.randint(0, 1) for _ in range(W)], d); cs.append(comp(r))
    print(f"  delay {d}: comp {sum(cs)/8:.3f}")
