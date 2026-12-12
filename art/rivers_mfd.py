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
# --- D8 (single steepest neighbour) vs MFD (split among all lower neighbours) ---
import sys
DIRS=[(dx,dy) for dx in (-1,0,1) for dy in (-1,0,1) if dx or dy]
def lower(x,y):
    r=[]
    for dx,dy in DIRS:
        nx,ny=x+dx,y+dy
        if 0<=nx<N and 0<=ny<N and H[ny][nx]<H[y][x]:
            r.append(((H[y][x]-H[ny][nx])/math.hypot(dx,dy),(dx,dy),(nx,ny)))
    return r
cells=sorted(down,key=lambda c:-H[c[1]][c[0]])
def route(P):
    """P=None: D8. Otherwise split by slope**P. Returns edge flows {(a,b):q}."""
    area={c:1.0 for c in cells}; edges={}
    for c in cells:
        L=lower(*c)
        if not L: continue
        if P is None:
            L=[max(L)]; w=[1.0]
        else:
            w=[s**P for s,_,_ in L]; t=sum(w); w=[v/t for v in w]
        for (s,d,n),wi in zip(L,w):
            q=area[c]*wi; area[n]+=q; edges[(c,n)]=q
    return edges
def shares(edges):
    tot={d:0.0 for d in DIRS}
    for (a,b),q in edges.items(): tot[(b[0]-a[0],b[1]-a[1])]+=q
    s=sum(tot.values()); return {d:v/s for d,v in tot.items()}
def report(name,edges):
    sh=shares(edges)
    ax=sum(v for d,v in sh.items() if 0 in d); dg=1-ax
    ent=-sum(v*math.log2(v) for v in sh.values() if v>0)
    print(f"{name:8s} axis {ax:.3f} diag {dg:.3f} entropy {ent:.3f}/3.000 bits")
E={'D8':route(None),'MFD p=1':route(1.0),'MFD p=2':route(2.0)}
for k,v in E.items(): report(k,v)
# isotropic would put 4 axis dirs at length 1 and 4 diagonals at sqrt2 per unit angle: expected axis share by direction
print("(equal use of all 8 directions: axis 0.500, entropy 3.000)",file=sys.stderr)
edges=E['MFD p=2']
tot={}
for (a,b),q in edges.items(): tot[a]=tot.get(a,0)+0
S=8
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*S} {N*S}" width="720" height="720">','<rect width="100%" height="100%" fill="#f2ead7"/>']
rnd=random.Random(1212)
jit={c:(rnd.uniform(-.35,.35),rnd.uniform(-.35,.35)) for c in cells}
pt=lambda c:((c[0]+.5+jit[c][0])*S,(c[1]+.5+jit[c][1])*S)
n=0
for (a,b),q in sorted(edges.items(),key=lambda kv:kv[1]):
    if q>=25:
        (x1,y1),(x2,y2)=pt(a),pt(b)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2f5d7c" stroke-width="{0.6+0.55*math.sqrt(q)**0.9:.2f}" stroke-linecap="round" opacity=".85"/>'); n+=1
out.append('</svg>')
open('2026-12-12-braided-rivers.svg','w').write("\n".join(out))
print("segments drawn:",n)
