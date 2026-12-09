"""Is delay 1's compressibility real structure? Other measures than zlib on the whole grid:
distinct rows, repeat period in the tail, zlib after shuffling the rows (keeps density,
destroys vertical order), and a small picture of a k=2 grid.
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


def distinct(rows): return len(set(map(tuple, rows)))
def period(rows):
    # smallest p such that the last 100 rows repeat with period p, else None
    t = rows[-100:]
    for p in range(1, 100):
        if all(t[i] == t[i+p] for i in range(100-p)): return p
    return None
def shuffled(rows, rng):
    r = rows[:]; rng.shuffle(r); return r

rng = random.Random(5)
print("k live cells | delay: distinct rows/300, tail period, comp, comp after row shuffle (8 starts)")
for k in (1, 2, 3, 5):
    for d in (0, 1, 2):
        D, P, C, S = [], [], [], []
        for _ in range(8):
            s = [0]*W
            for p in rng.sample(range(W), k): s[p] = 1
            r = run(s, d)
            D.append(distinct(r)); P.append(period(r)); C.append(comp(r)); S.append(comp(shuffled(r, rng)))
        print(f"  k={k} d={d}: distinct {sum(D)/8:.0f}  periodic {sum(p is not None for p in P)}/8  comp {sum(C)/8:.3f}  shuffled {sum(S)/8:.3f}")
rng = random.Random(1)
s = [0]*W
for p in rng.sample(range(W), 2): s[p] = 1
print("k=2 delay 1, first 40 rows, columns 0-99:")
for row in run(s, 1)[:40]: print("".join(".#"[b] for b in row[:100]))
