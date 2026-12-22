"""Check hack.py's A and L bookkeeping on cases computable by hand, then check fit()."""
import math
from hack import accumulate, fit

# 1. Chain of n cells along a row, outlet at x=0. Cell x collects x..n-1:
#    A = n-x, L = n-1-x.
n = 50
down = {(x, 0): (x - 1, 0) if x else None for x in range(n)}
A, L = accumulate(down, sorted(down))
assert all(A[(x, 0)] == n - x and L[(x, 0)] == n - 1 - x for x in range(n))
print("chain: A = n-x, L = n-1-x everywhere  OK")

# 2. Comb: spine along y=0 (outlet x=0), each spine cell has a tooth of m cells above it.
#    Spine cell x: A = (n-x)(m+1); longest path = the far tooth: m up + (n-1-x) along: L = n-1-x+m.
n, m = 30, 10
down = {(x, 0): (x - 1, 0) if x else None for x in range(n)}
for x in range(n):
    for y in range(1, m + 1):
        down[(x, y)] = (x, y - 1)
A, L = accumulate(down, sorted(down))
for x in range(n):
    assert A[(x, 0)] == (n - x) * (m + 1), (x, A[(x, 0)])
    assert abs(L[(x, 0)] - (n - 1 - x + m)) < 1e-9, (x, L[(x, 0)])
print(f"comb: A=(n-x)(m+1), L=n-1-x+m  OK  (n={n}, m={m})")

# 3. Diagonal chain: every step is sqrt(2) long.
down = {(i, i): (i - 1, i - 1) if i else None for i in range(20)}
A, L = accumulate(down, sorted(down))
assert abs(L[(19, 19)] - 0) < 1e-9 and abs(L[(0, 0)] - 19 * math.sqrt(2)) < 1e-9
print("diagonal chain: outlet L = 19*sqrt(2)  OK")

# 4. fit() on exact power laws (it fits log(L+1), so feed it L = A^h - 1).
for h in (0.5, 0.8):
    data = [(a, a ** h - 1) for a in range(10, 2000, 7)]
    print(f"fit on L+1 = A^{h} -> h = {fit(data):.4f}")
# and on the raw L = A^h the +1 offset bends it:
data = [(a, a ** 0.5) for a in range(10, 2000, 7)]
print(f"fit on L = A^0.5 (offset not cancelled) -> h = {fit(data):.4f}")
