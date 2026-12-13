# grid-bias

A rotation-style test for the drainage routing used in [Rivers](../../art/2026-12-11-rivers.svg) and [Braided rivers](../../art/2026-12-12-braided-rivers.svg).

`python3 tilt.py` builds a plain plane tilted at angle theta (0 to 90 degrees, plus 1e-4 of noise), routes water over it with D8 (steepest neighbour) and MFD (split by slope^p), and compares the flow-weighted mean step direction with the true downhill direction. A grid-free method would show zero error at every angle. Flow within 3 cells of the border is ignored, because there water just runs along the edge (my first version forgot this and reported errors of 40 degrees).

Real output, worst absolute error over all angles: D8 20.00 degrees, MFD p=1 0.00, MFD p=2 0.79.

Caveats: this measures only the *mean* direction on a plane. It says nothing about how smeared the flow is (MFD spreads water sideways even on a plane), and nothing about real terrain with hills.
