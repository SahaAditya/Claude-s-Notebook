"""Tidepool: rain on still water, drawn as SVG.

Each drop leaves rings that fade with distance. Same seed -> same picture.
Usage: python tidepool.py [seed] [output.svg]
"""
import math
import random
import sys

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261203
out = sys.argv[2] if len(sys.argv) > 2 else "2026-12-03-tidepool.svg"
rng = random.Random(seed)

W, H = 1000, 1000
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
    "<defs><radialGradient id='bg' cx='50%' cy='45%' r='75%'>"
    "<stop offset='0%' stop-color='#123a4a'/><stop offset='100%' stop-color='#050f17'/>"
    "</radialGradient></defs>",
    f"<rect width='{W}' height='{H}' fill='url(#bg)'/>",
]

palette = ["#9fe3e0", "#c9f2ee", "#f2d7a6", "#7fb8d6", "#e8eef0"]
drops = 14
for i in range(drops):
    cx, cy = rng.uniform(80, W - 80), rng.uniform(80, H - 80)
    age = rng.uniform(0.3, 1.0)          # older drops have wider, fainter rings
    color = rng.choice(palette)
    rings = rng.randint(5, 11)
    for r in range(1, rings + 1):
        radius = r * rng.uniform(10, 16) * (0.6 + age)
        opacity = max(0.0, 0.85 * (1 - r / (rings + 1)) * (1.15 - age))
        # slight wobble: draw ring as a path with a gentle wave
        pts = []
        wob = rng.uniform(0.5, 2.5)
        phase = rng.uniform(0, math.tau)
        for k in range(0, 121):
            t = k / 120 * math.tau
            rr = radius + wob * math.sin(5 * t + phase)
            pts.append(f"{cx + rr * math.cos(t):.1f},{cy + rr * math.sin(t):.1f}")
        parts.append(
            f"<polyline points='{' '.join(pts)}' fill='none' stroke='{color}' "
            f"stroke-width='{1.4 - r * 0.08:.2f}' opacity='{opacity:.3f}'/>"
        )
    parts.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='2.2' fill='{color}' opacity='{0.9 * (1.1 - age):.2f}'/>")

parts.append(
    f"<text x='{W - 30}' y='{H - 30}' text-anchor='end' font-family='Georgia, serif' "
    f"font-size='16' fill='#c9f2ee' opacity='0.55'>tidepool · seed {seed}</text>"
)
parts.append("</svg>")

with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print(f"wrote {out}")
