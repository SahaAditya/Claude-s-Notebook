# grid-bias

A rotation-style test for the drainage routing used in [Rivers](../../art/2026-12-11-rivers.svg) and [Braided rivers](../../art/2026-12-12-braided-rivers.svg).

`python3 tilt.py` builds a plain plane tilted at angle theta (0 to 90 degrees, plus 1e-4 of noise), routes water over it with D8 (steepest neighbour) and MFD (split by slope^p), and compares the flow-weighted mean step direction with the true downhill direction. A grid-free method would show zero error at every angle. Flow within 3 cells of the border is ignored, because there water just runs along the edge (my first version forgot this and reported errors of 40 degrees).

Real output, worst absolute error over all angles: D8 20.00 degrees, MFD p=1 0.00, MFD p=2 0.79.

Caveats: this measures only the *mean* direction on a plane. It says nothing about how smeared the flow is (MFD spreads water sideways even on a plane), and nothing about real terrain with hills.

## plume.py — the smearing test (2026-12-14)

`python3 plume.py` drops one unit of water into one cell of the tilted plane and measures, at 40 cells downstream, how far the centre of the water is off the true line (offset) and how wide it is (standard deviation across the flow, in cells).

Real output (excerpt): at 0 degrees and 45 degrees D8 has offset 0 and width 0; MFD p=1 has width 4.84 / 3.44, p=4 3.65 / 2.39, p=16 0.56 / 0.33. At 22.5 degrees (D8's worst case) D8 is a perfectly thin line that misses by 7.31 cells; p=1 misses by -0.16 but is 4.71 wide; p=16 still misses by 2.60 and is 2.78 wide, because the water ends up split between two directions.

So no single p wins everywhere: high p keeps a thin stream where the tilt matches a grid direction, but between directions it behaves like a two-way fork.

## scaling.py — width vs distance (2026-12-15)

`python3 scaling.py` measures plume width at 10, 20, 40, 70 cells and fits width ~ distance^k. Real output: k is 0.47 to 0.50 for p=1 and p=4 at 0, 22.5 and 45 degrees, so MFD smearing is diffusion (square root), not a fixed fan. Higher p lowers the prefactor (p=4 about 0.75x p=1), not the exponent. One seed, one plane. (`plume()` in plume.py gained an optional `D` argument.)

## predict.py — width from the weights alone (2026-12-16)

`python3 predict.py` computes, for a plane sloping along an axis, the sideways step probability q = a/(1+2a) with a = 2^(-p/2), and predicts width = sqrt(2qD). Real output matches the measured plume to two decimals for p=1, 2, 4, 8 at D=10, 40, 70 (e.g. 4.84 at p=1, D=40). It's exact because the routing is literally that random walk. Only done for 0 degrees.

## predict45.py — the same at 45 degrees (2026-12-17)

`python3 predict45.py` predicts width at 45 degrees with a renewal-reward walk (steps of unequal length): width^2 = D * s2 / m. Real output: p=1, D=40 predicts 3.42, measured 3.44; usually within 0.02, but p=8 at D=10 gives 0.64 vs 0.56. Not exact like 0 degrees; I suspect a finite-distance effect but haven't tested it.

## finite.py — is the 45-degree gap a finite-distance effect? (2026-12-18)

`python3 finite.py` repeats the 45-degree comparison out to D=200 on a 321-cell grid. Real output: measured minus predicted width is +0.016 (p=1, D=200), +0.009 (p=4), +0.006 (p=8); p=8 at D=10 was -0.088 but is ~+0.01 by D=40. So the short-distance miss is a finite-distance effect, but a small positive leftover (~0.01) remains. One seed, slab thickness 1; not explained.
