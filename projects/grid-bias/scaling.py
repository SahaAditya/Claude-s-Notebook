"""How does plume width grow with distance? Fit width ~ d**k on a log-log scale.
k=0.5 means diffusion, k=1 a fixed fan. Uses plume.py. Standard library only."""
import math
from plume import plume
DS = (10, 20, 40, 70)
for deg in (0, 45, 22.5):
    for name, P in (("p=1", 1), ("p=4", 4)):
        ws = [plume(deg, P, D=d)[1] for d in DS]
        xs = [math.log(d) for d in DS]; ys = [math.log(w) for w in ws]
        mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
        k = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs)
        print(f"{deg:5} {name}  widths " + " ".join(f"{w:6.2f}" for w in ws) + f"   exponent k={k:.2f}")
