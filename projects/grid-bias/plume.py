"""Plume test: drop one unit of water in one cell of a tilted plane and see how far
it spreads sideways after travelling ~40 cells. D8 should keep one line (but may point
the wrong way); MFD with slope**p smears. Standard library only."""
import math, random
N = 161; D = 40
DIRS = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
def plume(deg, P, seed=1, D=D):
    rnd = random.Random(seed); th = math.radians(deg)
    ux, uy = math.cos(th), math.sin(th)
    H = [[-(x*ux + y*uy) + rnd.uniform(0, 1e-6) for x in range(N)] for y in range(N)]
    sx = sy = N // 2
    cells = sorted(((x, y) for x in range(N) for y in range(N)), key=lambda c: -H[c[1]][c[0]])
    w_in = {(sx, sy): 1.0}
    for x, y in cells:
        q = w_in.get((x, y), 0)
        if not q: continue
        L = [((H[y][x]-H[y+dy][x+dx])/math.hypot(dx, dy), dx, dy) for dx, dy in DIRS
             if 0 <= x+dx < N and 0 <= y+dy < N and H[y+dy][x+dx] < H[y][x]]
        if not L: continue
        if P is None: L = [max(L)]; ws = [1.0]
        else:
            ws = [s**P for s, *_ in L]; t = sum(ws); ws = [v/t for v in ws]
        for (s, dx, dy), wi in zip(L, ws):
            w_in[(x+dx, y+dy)] = w_in.get((x+dx, y+dy), 0) + q*wi
    tot = m1 = m2 = 0.0
    for (x, y), q in w_in.items():
        a = (x-sx)*ux + (y-sy)*uy; t = -(x-sx)*uy + (y-sy)*ux   # along, across
        if abs(a - D) < 0.5:
            tot += q; m1 += q*t; m2 += q*t*t
    m1 /= tot; return m1, math.sqrt(max(m2/tot - m1*m1, 0))
if __name__ == "__main__":
    print("angle  method   offset  width(sd, cells)   [offset = sideways miss at 40 cells]")
    for deg in (0, 22.5, 45):
        for name, P in (("D8", None), ("p=1", 1), ("p=2", 2), ("p=4", 4), ("p=8", 8), ("p=16", 16)):
            o, s = plume(deg, P)
            print(f"{deg:5} {name:>6}  {o:7.2f}  {s:7.2f}")
