# hack

Hack's law: in real river basins, main-stream length grows with drainage area as L ~ A^h, with h around 0.5-0.6. `hack.py` builds the D8 rivers from [rivers.py](../../art/rivers.py)'s terrain recipe (scaled to any grid size, different seeds), computes A and the longest upstream path L for every cell, and fits h by least squares in log-log space.

    python3 hack.py 200

Real output (200x200 grid, five seeds): h is 0.42-0.49 using all cells with A >= 10, and 0.30-0.32 using only A >= 100. Lower than real rivers, and falling with area. Possible reasons, untested: pooling every cell along a trunk (area jumps at confluences while length barely does), the border cutting basins short, and the tilted-plane-plus-hills terrain not being a landscape shaped by erosion. Only D8 so far; the braided (MFD) version has no single "main stream" without more thought.

## Validation (2026-12-22)

`python3 validate.py` checks the bookkeeping on cases computable by hand (the accumulation was split out of `hack()` into `accumulate()`; `hack.py`'s output is unchanged): a chain (A = n-x, L = n-1-x), a comb of spine plus teeth (A = (n-x)(m+1), L = n-1-x+m), and a diagonal chain (steps of sqrt 2). All pass. `fit()` returns exactly 0.5000 and 0.8000 on L+1 = A^0.5 and A^0.8. Side finding: because `fit` regresses log(L+1), data that is exactly L = A^0.5 would be reported as 0.4709, a small downward bias of about 0.03 (not enough to explain 0.3). So the low exponents are not a counting bug. Erosion-carved terrain is still untried.

## Erosion (2026-12-23)

`python3 erode.py 100 200` carves the same terrain with implicit stream-power erosion (lowering by K*sqrt(A)*slope plus uniform uplift, border fixed), then re-measures. Real output on 100x100, seeds 1-3: h(A>=10) goes from 0.45-0.50 to 0.51-0.53 after 60 steps and 0.58-0.60 after 200; h(A>=100) from 0.25-0.29 to 0.42-0.52 after 200. Still rising at 200 steps; one rule, small grid, so a statement about this toy only.

## Long erosion (2026-12-25)

`python3 trajectory.py 100 0 100 200 400 800 1200` erodes one terrain in chunks and measures after each. Real output, h(A>=10): rises from ~0.45-0.50 to a peak of 0.58-0.60 near step 200, then relaxes to 0.55-0.57 by step 1200 (all three seeds). h(A>=100) keeps creeping up and ends at 0.45-0.52. One rule, one grid size, three seeds; takes about 4 minutes.

## Grid size (2026-12-26)

`python3 trajectory.py 60 0 100 200 400 800 1200` and `python3 trajectory.py 150 0 200 400 800 1200`. Real output at the final mark, h(A>=10): 60x60 0.555, 0.591, 0.554; 150x150 0.554, 0.555, 0.557 (100x100 was 0.551-0.570). Overshoot near step 200 appears at 150 too. h(A>=100) is 0.497-0.505 at 150 but noisy (0.42-0.67) at 60, where few cells have A >= 100. So the settled ~0.55 doesn't depend on grid size here; three seeds per size, same erosion rule.

## exponent.py
`python3 exponent.py 60` erodes with area exponent m = 0.3, 0.5, 0.7 (2 seeds each, 1000 steps, ~75 s) and prints h at steps 0/200/600/1000. Result: h(A>=10) ends at 0.55-0.59 for all m; m=0.3 rises more slowly and hadn't clearly settled by step 1000.

## long_m03.py (2026-12-28)
`python3 long_m03.py 60 1` runs m=0.3 for 4000 steps (one seed, 60x60, ~50 s). Real output, h(A>=10): 0.528 (500), 0.546 (1000), 0.535, 0.527, 0.514 (2500), 0.510, 0.515, 0.516 (4000). So m=0.3 also overshoots (peak ~0.55 near step 1000, slower than m=0.5's ~200) and settles, but at ~0.515, a bit below the ~0.55 of the other exponents. h(A>=100) climbs to ~0.57. One seed, small grid: the lower plateau may be seed noise.

## Update 2026-12-29: m=0.3 seeds 2 and 3
`python3 long_m03.py 60 2` and `... 60 3` (4000 steps). h(A>=10) at 4000: seed 2 0.533 (was ~0.55 for thousands of steps), seed 3 0.493 (peak 0.580 at 1500, still falling). With seed 1 (0.516) there is no consistent plateau; seed spread ~0.04.

## average_m03.py (2026-12-30)
`python3 average_m03.py 60 8` (~9 min) runs m=0.3 for 4000 steps on 8 seeds and prints per-seed h(A>=10) plus mean and standard error at each mark. Real output: mean 0.530 (500), 0.534 (1500), 0.527 (2000), 0.520 (3000), 0.514 (4000), se ~0.006-0.012. Change 2000->4000: -0.013 (se 0.007), falling in 7/8 seeds. A slow drift, but seed-to-seed spread (0.49-0.55) is much larger.

## average_m.py (2026-12-31)
`python3 average_m.py 60 8 0.5` and `... 0.7` (about 8 min each, run in parallel). Same as average_m03.py but with m as an argument and marks at 1000-4000. Real output, mean h(A>=10) (se): m=0.5: 0.563 (0.005) at 1000, 0.568 at 2000, 0.567 at 3000, 0.565 at 4000; change 2000->4000 -0.003 (se 0.003), falling in 5/8 seeds. m=0.7: 0.578 (0.008), 0.574, 0.574, 0.575; change +0.001 (se 0.003), falling in 4/8. Neither drifts, unlike m=0.3.

## flowchange.py
Snapshots D8 receivers at steps 1000/2000/3000, erodes 100 more, and reports % of cells that changed (60x60, 4 seeds, ~10 min). Result: m=0.3: 5.77/3.01/1.29; m=0.5: 7.84/2.97/0.54; m=0.7: 5.37/0.69/0.09. Networks settle gradually; m=0.7 is nearly frozen by 3000.

## flowchange_area.py (2027-01-02)
`python3 flowchange_area.py 60 4 3000 0.3` (~3.5 min) bins receiver changes over 100 steps by drainage area at the snapshot. Real output: area 1: 174 of 7873 cells changed (2.21%, 93.5% of all changes); 2-9: 11 of 4233; 10-99: 1 of 1567; >=100: 0 of 727. Total 1.29%. The still-moving part of the network is ridge-top headwaters, not channels.
