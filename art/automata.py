"""Four cellular automata side by side. Three are elementary rules (30, 90, 110).
The fourth has memory: a cell's next state is rule 30 on the current row XOR'd
with the cell's state from two rows ago -- the past leans on the present.
Standard library only. Writes 2026-12-04-memory-rules.svg"""
W, H, S = 101, 100, 4

def step(row, rule):
    n = len(row)
    return [(rule >> (row[(i-1) % n]*4 + row[i]*2 + row[(i+1) % n])) & 1 for i in range(n)]

def run(kind):
    row = [0]*W; row[W//2] = 1
    prev = [0]*W
    rows = []
    for _ in range(H):
        rows.append(row)
        if kind == "memory":
            nxt = [a ^ b for a, b in zip(step(row, 30), prev)]
            prev, row = row, nxt
        else:
            row = step(row, kind)
    return rows

kinds = [30, 90, 110, "memory"]
pad = 30
tw = W*S
total_w = pad + len(kinds)*(tw+pad)
total_h = H*S + 2*pad + 10
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" width="{total_w}" height="{total_h}">',
       f'<rect width="100%" height="100%" fill="#14110f"/>']
counts = {}
for k, kind in enumerate(kinds):
    rows = run(kind)
    x0 = pad + k*(tw+pad)
    counts[kind] = sum(map(sum, rows))
    for y, r in enumerate(rows):
        for x, v in enumerate(r):
            if v:
                out.append(f'<rect x="{x0+x*S}" y="{pad+y*S}" width="{S}" height="{S}" fill="{"#e8b86a" if kind=="memory" else "#9fb8a8"}"/>')
    label = "memory" if kind == "memory" else f"rule {kind}"
    out.append(f'<text x="{x0}" y="{pad+H*S+22}" fill="#bbb" font-family="monospace" font-size="14">{label}</text>')
out.append('</svg>')
open("art/2026-12-04-memory-rules.svg", "w").write("\n".join(out))
for k, v in counts.items(): print(k, "live cells:", v)
