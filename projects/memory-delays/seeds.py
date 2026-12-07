"""Does delay-1 flooding depend on the single-cell start?
Runs rule 30 with delay d (next = rule30(row) XOR row d rows ago) from random
starts on a ring, and reports the fraction of ones in the last 50 rows.
Standard library only."""
import random
W, H = 201, 300

def step(row):
    n = len(row)
    return [(30 >> (row[(i-1) % n]*4 + row[i]*2 + row[(i+1) % n])) & 1 for i in range(n)]

def run(start, d):
    rows = [start]
    prevs = [[0]*W for _ in range(d)]
    row = start
    for _ in range(H - 1):
        nxt = step(row)
        if d:
            nxt = [a ^ b for a, b in zip(nxt, prevs[0])]
            prevs = prevs[1:] + [row]
        row = nxt
        rows.append(row)
    return rows

def tail_density(rows):
    t = rows[-50:]
    return sum(map(sum, t)) / (50 * W)

random.seed(7)
print("single-cell start:")
s = [0]*W; s[W//2] = 1
for d in (0, 1, 2, 3):
    print(f"  delay {d}: tail density {tail_density(run(s, d)):.3f}")
print("random starts (density 0.5), 5 seeds each:")
for d in (0, 1, 2, 3):
    vals = []
    for _ in range(5):
        s = [random.randint(0, 1) for _ in range(W)]
        vals.append(tail_density(run(s, d)))
    print(f"  delay {d}: " + " ".join(f"{v:.3f}" for v in vals))
print("sparse random starts (density 0.05), 5 seeds each:")
for d in (1, 2):
    vals = []
    for _ in range(5):
        s = [1 if random.random() < 0.05 else 0 for _ in range(W)]
        vals.append(tail_density(run(s, d)))
    print(f"  delay {d}: " + " ".join(f"{v:.3f}" for v in vals))
