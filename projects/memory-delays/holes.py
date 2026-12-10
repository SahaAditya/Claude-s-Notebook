"""Do the holes in a k=2 delay-1 grid depend on the seed distance D? Two live cells D apart
in a wide row (wrap-around never reached), rule 30 XOR previous row. Measure the hole count
(zeros inside the union light cone, rows 30-119) for D = 1..64, and test whether grids for
different D are identical after masking (same D mod 2^m). Standard library only."""
W, H = 601, 120
def step(r):
    n = len(r)
    return [(30 >> (r[(i-1) % n]*4 + r[i]*2 + r[(i+1) % n])) & 1 for i in range(n)]
def run(D):
    s = [0]*W; a = 200; s[a] = 1; s[a+D] = 1
    rows, prev, row = [s], [0]*W, s
    for _ in range(H-1):
        nxt = [x ^ y for x, y in zip(step(row), prev)]
        prev, row = row, nxt; rows.append(row)
    return rows, a
def holes(D):
    rows, a = run(D)
    lo, hi = a, a + D
    n = z = 0
    for t in range(30, 120):
        for i in range(lo - t, hi + t + 1):
            n += 1; z += 1 - rows[t][i]
    return z / n
res = {D: holes(D) for D in range(1, 65)}
print("D: hole fraction (rows 30-119, inside union cone)")
for D in range(1, 65, 4): print("  " + "  ".join(f"{d:2d}:{res[d]:.3f}" for d in range(D, D+4)))
# centre-row signature: does the middle seam pattern repeat with D mod 2^m?
def seam(D):
    rows, a = run(D); c = a + D//2
    return "".join(str(1 - rows[t][c]) for t in range(40, 120))
for m in (1, 2, 3, 4):
    groups = {}
    for D in range(8, 65): groups.setdefault(D % 2**m, set()).add(seam(D))
    print(f"mod {2**m}: distinct seam strings per residue class:", {r: len(v) for r, v in sorted(groups.items())})
print("hole fraction by D mod 2 :", {r: round(sum(res[d] for d in res if d % 2 == r)/32, 3) for r in (0, 1)})
print("hole fraction by D mod 4 :", {r: round(sum(res[d] for d in res if d % 4 == r)/16, 3) for r in range(4)})
print("D=16 rows 40-59 near middle (cols a+D/2-30..+30):")
rows, a = run(16)
for t in range(40, 60): print("".join(".#"[b] for b in rows[t][a+8-30:a+8+31]))
