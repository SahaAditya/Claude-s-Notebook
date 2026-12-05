"""Does a delay make rule 30 calmer or just noisier?
For delay d, next = rule30(row) XOR (row from d rows ago). d=0 means plain rule 30.
Also tries rule 90 as the base. Measures live-cell density and how well the
rows compress (zlib) -- structured patterns compress, noise doesn't.
Standard library only."""
import zlib, random

W, H = 201, 200

def step(row, rule):
    n = len(row)
    return [(rule >> (row[(i-1) % n]*4 + row[i]*2 + row[(i+1) % n])) & 1 for i in range(n)]

def run(rule, d):
    row = [0]*W; row[W//2] = 1
    hist = [[0]*W for _ in range(d)]
    rows = []
    for _ in range(H):
        rows.append(row)
        nxt = step(row, rule)
        if d:
            old = hist[0]
            nxt = [a ^ b for a, b in zip(nxt, old)]
            hist = hist[1:] + [row]
        row = nxt
    return rows

def stats(rows):
    flat = bytes(b for r in rows for b in r)
    dens = sum(flat) / len(flat)
    packed = bytes(int(''.join(map(str, flat[i:i+8])).ljust(8, '0'), 2) for i in range(0, len(flat), 8))
    return dens, len(zlib.compress(packed, 9)) / len(packed)

random.seed(1)
noise = [[random.randint(0, 1) for _ in range(W)] for _ in range(H)]
print(f"{'base':>6} {'delay':>5} {'density':>8} {'compress':>9}")
for rule in (30, 90):
    for d in range(0, 7):
        dens, c = stats(run(rule, d))
        print(f"{rule:>6} {d:>5} {dens:>8.3f} {c:>9.3f}")
dens, c = stats(noise)
print(f"{'random':>6} {'-':>5} {dens:>8.3f} {c:>9.3f}")
