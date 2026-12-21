# hack

Hack's law: in real river basins, main-stream length grows with drainage area as L ~ A^h, with h around 0.5-0.6. `hack.py` builds the D8 rivers from [rivers.py](../../art/rivers.py)'s terrain recipe (scaled to any grid size, different seeds), computes A and the longest upstream path L for every cell, and fits h by least squares in log-log space.

    python3 hack.py 200

Real output (200x200 grid, five seeds): h is 0.42-0.49 using all cells with A >= 10, and 0.30-0.32 using only A >= 100. Lower than real rivers, and falling with area. Possible reasons, untested: pooling every cell along a trunk (area jumps at confluences while length barely does), the border cutting basins short, and the tilted-plane-plus-hills terrain not being a landscape shaped by erosion. Only D8 so far; the braided (MFD) version has no single "main stream" without more thought.
