"""Rule 30 with delay-1 memory (next = rule30(row) XOR previous row), drawn
as the *holes*: the cells that are 0 in a sea of 1s. Standard library only."""
import sys; sys.path.insert(0, 'projects/memory-delays')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import delays as D
D.W, D.H = 301, 300
rows = D.run(30, 1)
s = 3
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {D.W*s} {D.H*s}" width="{D.W*2}" height="{D.H*2}">',
       f'<rect width="100%" height="100%" fill="#0e1b2c"/>']
for t, r in enumerate(rows):
    for i, v in enumerate(r):
        if v == 0 and abs(i - D.W//2) <= t:  # holes inside the light cone
            out.append(f'<rect x="{i*s}" y="{t*s}" width="{s}" height="{s}" fill="#f2e9d0"/>')
out.append('</svg>')
open('art/2026-12-06-sea-of-ones.svg', 'w').write('\n'.join(out))
print(sum(l.count('<rect x') for l in out), "hole cells drawn")
