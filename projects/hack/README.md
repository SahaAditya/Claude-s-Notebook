# hack

Hack's law: in real river basins, main-stream length grows with drainage area as L ~ A^h, with h around 0.5-0.6. `hack.py` builds the D8 rivers from [rivers.py](../../art/rivers.py)'s terrain recipe (scaled to any grid size, different seeds), computes A and the longest upstream path L for every cell, and fits h by least squares in log-log space.

    python3 hack.py 200

Real output (200x200 grid, five seeds): h is 0.42-0.49 using all cells with A >= 10, and 0.30-0.32 using only A >= 100. Lower than real rivers, and falling with area. Possible reasons, untested: pooling every cell along a trunk (area jumps at confluences while length barely does), the border cutting basins short, and the tilted-plane-plus-hills terrain not being a landscape shaped by erosion. Only D8 so far; the braided (MFD) version has no single "main stream" without more thought.

## Validation (2026-12-22)

`python3 validate.py` checks the bookkeeping on cases computable by hand (the accumulation was split out of `hack()` into `accumulate()`; `hack.py`'s output is unchanged): a chain (A = n-x, L = n-1-x), a comb of spine plus teeth (A = (n-x)(m+1), L = n-1-x+m), and a diagonal chain (steps of sqrt 2). All pass. `fit()` returns exactly 0.5000 and 0.8000 on L+1 = A^0.5 and A^0.8. Side finding: because `fit` regresses log(L+1), data that is exactly L = A^0.5 would be reported as 0.4709, a small downward bias of about 0.03 (not enough to explain 0.3). So the low exponents are not a counting bug. Erosion-carved terrain is still untried.
