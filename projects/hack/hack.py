"""Hack's law on my D8 rivers: main-stream length L vs drainage area A, L ~ A^h.
Real rivers: h ~ 0.5-0.6. A plain tilted plane gives h = 0.5 (L ~ sqrt(A)) only
if basins are compact; elongated basins push h up. Stdlib only."""
import random, math, heapq, sys

def terrain(N, seed):
    random.seed(seed)
    bumps = [(random.uniform(0,N), random.uniform(0,N), random.uniform(.11*N,.33*N), random.uniform(.4,1)) for _ in range(14)]
    bumps += [(random.uniform(0,N), random.uniform(0,N), random.uniform(.03*N,.08*N), random.uniform(.05,.2)) for _ in range(int(140*(N/90)**2))]
    def h(x, y):
        v = 0.006*(N-y)
        for bx,by,r,a in bumps: v += a*math.exp(-((x-bx)**2+(y-by)**2)/(2*r*r))
        return v + random.uniform(0,.01)
    return [[h(x,y) for x in range(N)] for y in range(N)]

def d8(H, N):
    seen=[[False]*N for _ in range(N)]; down={}; pq=[]; order=[]
    for i in range(N):
        for x,y in ((i,0),(i,N-1),(0,i),(N-1,i)):
            if not seen[y][x]: seen[y][x]=True; heapq.heappush(pq,(H[y][x],x,y)); down[(x,y)]=None
    while pq:
        e,x,y=heapq.heappop(pq); order.append((x,y))
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                nx,ny=x+dx,y+dy
                if (dx or dy) and 0<=nx<N and 0<=ny<N and not seen[ny][nx]:
                    seen[ny][nx]=True; down[(nx,ny)]=(x,y); H[ny][nx]=max(H[ny][nx],e+1e-6); heapq.heappush(pq,(H[ny][nx],nx,ny))
    for (x,y) in list(down):
        if down[(x,y)] is None: continue
        best,bs=down[(x,y)],0
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                nx,ny=x+dx,y+dy
                if (dx or dy) and 0<=nx<N and 0<=ny<N:
                    sl=(H[y][x]-H[ny][nx])/math.hypot(dx,dy)
                    if sl>bs: bs,best=sl,(nx,ny)
        down[(x,y)]=best
    return down, order

def accumulate(down, order):
    """Drainage area A and longest upstream path L for every cell.
    `order` lists cells so that every cell comes after its downstream cell."""
    A = {c:1 for c in down}; L = {c:0.0 for c in down}
    for c in reversed(order):                      # high cells first
        d = down[c]
        if d:
            A[d] += A[c]
            L[d] = max(L[d], L[c] + math.hypot(c[0]-d[0], c[1]-d[1]))
    return A, L

def hack(N, seed):
    down, order = d8(terrain(N, seed), N)
    A, L = accumulate(down, order)
    return [(A[c], L[c]) for c in down if A[c] >= 10]

def fit(pts):
    xs=[math.log(a) for a,_ in pts]; ys=[math.log(l+1) for _,l in pts]
    n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    print(f"grid {N}x{N}; exponent h in L ~ A^h, for cells with A >= 10 (and A >= 100)")
    for seed in (1, 2, 3, 4, 5):
        pts = hack(N, seed)
        big = [p for p in pts if p[0] >= 100]
        print(f"seed {seed}: cells={len(pts):5d}  h(A>=10)={fit(pts):.3f}  h(A>=100)={fit(big):.3f} (n={len(big)})")
