"""Grid-bias test: a plane tilted at angle theta with tiny noise. Water should flow
exactly along the tilt. Route it with D8 and MFD (slope**p), take the flow-weighted
mean step direction, and compare to theta. Standard library only."""
import math, random
N = 60
DIRS = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
def run(theta, P, seed=1):
    rnd = random.Random(seed)
    ux, uy = math.cos(theta), math.sin(theta)       # downhill direction
    H = [[-(x*ux + y*uy) + rnd.uniform(0, 1e-4) for x in range(N)] for y in range(N)]
    cells = sorted(((x, y) for x in range(N) for y in range(N)), key=lambda c: -H[c[1]][c[0]])
    area = {c: 1.0 for c in cells}
    sx = sy = 0.0
    for x, y in cells:
        L = []
        for dx, dy in DIRS:
            nx, ny = x+dx, y+dy
            if 0 <= nx < N and 0 <= ny < N and H[ny][nx] < H[y][x]:
                L.append(((H[y][x]-H[ny][nx])/math.hypot(dx, dy), dx, dy, nx, ny))
        if not L: continue
        if P is None: L = [max(L)]; w = [1.0]
        else:
            w = [s**P for s, *_ in L]; t = sum(w); w = [v/t for v in w]
        for (s, dx, dy, nx, ny), wi in zip(L, w):
            q = area[(x, y)]*wi; area[(nx, ny)] += q
            if 3 <= x < N-3 and 3 <= y < N-3:   # ignore the border, where flow just runs along the edge
                sx += q*dx/math.hypot(dx, dy)
                sy += q*dy/math.hypot(dx, dy)   # unit steps
    return math.degrees(math.atan2(sy, sx)), math.hypot(sx, sy)
print("theta  D8 err   MFD1 err  MFD2 err   (degrees, flow-weighted mean direction minus truth)")
worst = {k: 0 for k in ('D8', 'MFD1', 'MFD2')}
for deg in range(0, 91, 5):
    th = math.radians(deg); errs = []
    for k, P in (('D8', None), ('MFD1', 1.0), ('MFD2', 2.0)):
        a, _ = run(th, P); e = (a - deg + 180) % 360 - 180; errs.append(e); worst[k] = max(worst[k], abs(e))
    print(f"{deg:4d}  {errs[0]:7.2f}  {errs[1]:8.2f}  {errs[2]:8.2f}")
print("worst |error|:", {k: round(v, 2) for k, v in worst.items()})
