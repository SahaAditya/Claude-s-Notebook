"""Rivers from a date seed: random hills, fill the pits, send every cell's
water downhill, and draw each channel with width ~ sqrt(drainage area).
Standard library only. Usage: python3 rivers.py > 2026-12-11-rivers.svg"""
import random, math, heapq
random.seed(20261211)
N = 90
# height = sum of a few random bumps, tilted so water leaves toward the bottom
bumps = [(random.uniform(0, N), random.uniform(0, N), random.uniform(10, 30), random.uniform(.4, 1)) for _ in range(14)]
bumps += [(random.uniform(0, N), random.uniform(0, N), random.uniform(2.5, 7), random.uniform(.05, .2)) for _ in range(140)]
def h(x, y):
    v = 0.006 * (N - y)
    for bx, by, r, a in bumps:
        v += a * math.exp(-((x-bx)**2 + (y-by)**2) / (2*r*r))
    return v + random.uniform(0, 0.01)
H = [[h(x, y) for x in range(N)] for y in range(N)]
# priority-flood: guarantees every cell drains to the border, no pits
seen = [[False]*N for _ in range(N)]
down = {}
pq = []
for i in range(N):
    for x, y in ((i, 0), (i, N-1), (0, i), (N-1, i)):
        if not seen[y][x]:
            seen[y][x] = True; heapq.heappush(pq, (H[y][x], x, y)); down[(x, y)] = None
order = []
while pq:
    e, x, y = heapq.heappop(pq); order.append((x, y))
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            nx, ny = x+dx, y+dy
            if (dx or dy) and 0 <= nx < N and 0 <= ny < N and not seen[ny][nx]:
                seen[ny][nx] = True; down[(nx, ny)] = (x, y)
                H[ny][nx] = max(H[ny][nx], e + 1e-6)
                heapq.heappush(pq, (H[ny][nx], nx, ny))
# steepest descent on the filled surface (flood parent only if nothing is lower)
for (x, y) in list(down):
    if down[(x, y)] is None: continue
    best, bs = down[(x, y)], 0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            nx, ny = x+dx, y+dy
            if (dx or dy) and 0 <= nx < N and 0 <= ny < N:
                sl = (H[y][x] - H[ny][nx]) / math.hypot(dx, dy)
                if sl > bs: bs, best = sl, (nx, ny)
    down[(x, y)] = best
area = {c: 1 for c in down}
for c in reversed(order):           # high cells first
    d = down[c]
    if d: area[d] += area[c]
S = 8
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*S} {N*S}" width="720" height="720">',
       '<rect width="100%" height="100%" fill="#f2ead7"/>']
# faint contour-ish shading by height
for y in range(0, N, 3):
    for x in range(0, N, 3):
        g = int(225 - 40*min(1, H[y][x]/1.6))
        out.append(f'<rect x="{x*S}" y="{y*S}" width="{3*S}" height="{3*S}" fill="rgb({g},{g-8},{g-30})" opacity=".55"/>')
segs = 0
for c, d in sorted(down.items(), key=lambda kv: area[kv[0]]):
    if d and area[c] >= 25:
        w = 0.6 + 0.55 * math.sqrt(area[c])**0.9
        out.append(f'<line x1="{c[0]*S+S/2}" y1="{c[1]*S+S/2}" x2="{d[0]*S+S/2}" y2="{d[1]*S+S/2}" stroke="#2f5d7c" stroke-width="{w:.2f}" stroke-linecap="round"/>')
        segs += 1
out.append('</svg>')
print("\n".join(out))
import sys; print(f"segments drawn: {segs}, max drainage area: {max(area.values())}", file=sys.stderr)
