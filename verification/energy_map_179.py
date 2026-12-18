"""Draw (179.4) directly from its two analytic branches. No plate data."""
from math import sqrt, log2
from pathlib import Path

rc=17+12*sqrt(2)
X=lambda r: 108+72*log2(r)
Y=lambda w: 538-43*log2(w)
def point(r,sign):
    z=(r+1+sign*sqrt(max(0,r*r-34*r+1)))/6
    w=(z-1)*(r+z)**2/((r-z)*(z+1)**2)
    return f"{X(r):.2f},{Y(w):.2f}"

svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 664" width="1050" height="664" role="img" aria-labelledby="title desc">
<title id="title">Energy dominance in a separated two-channel opening and shear test</title>
<desc id="desc">Two logarithmic axes show the exact onset of three transitions in dominance of work between a fastener and the sheets. The two branches meet at R equal to 17 plus 12 square root of 2.</desc>
<rect width="1050" height="664" fill="#f8fafb"/>
<g font-family="Arial, sans-serif" fill="#142e45">
<text x="52" y="45" font-size="26" font-weight="bold">When can the dominant share of work change three times?</text>
<text x="53" y="76" font-size="17">Static opening and axial shear   /   separated channels   /   logarithmic axes</text>
<rect x="108" y="108" width="864" height="430" fill="#ffffff"/>''']
for j in range(0,13,2):
    x=X(2**j)
    svg.append(f'<path d="M{x} 108V538" stroke="#d6e0e7"/><text x="{x}" y="565" text-anchor="middle" font-size="16">{2**j}</text>')
for j in range(0,11,2):
    y=Y(2**j)
    svg.append(f'<path d="M108 {y}H972" stroke="#d6e0e7"/><text x="94" y="{y+5}" text-anchor="end" font-size="16">{2**j}</text>')
rs=[rc*(4096/rc)**((i/240)**2) for i in range(241)]
hi=' '.join(point(r,-1) for r in rs)
lo=' '.join(point(r,1) for r in reversed(rs))
svg.append(f'''<polygon points="{hi} {lo}" fill="#d0eee7" fill-opacity="0.95"/>
<polyline points="{hi}" stroke="#126a60" stroke-width="3" fill="none"/>
<polyline points="{lo}" stroke="#126a60" stroke-width="3" fill="none"/>
<path d="M108 108V538H972" stroke="#19384a" stroke-width="2" fill="none"/>
<path d="M{X(rc):.2f} {Y(sqrt(rc)):.2f}V538" stroke="#b45622" stroke-width="2" stroke-dasharray="5 5"/>
<circle cx="{X(rc):.2f}" cy="{Y(sqrt(rc)):.2f}" r="5" fill="#b45622"/>
<text x="220" y="272" font-size="22" font-weight="bold">One crossover</text>
<text x="851" y="316" font-size="21" font-weight="bold" text-anchor="middle" fill="#11584e">Three crossovers</text>
<text x="456" y="478" text-anchor="end" font-size="16" fill="#9c4113">R = 17 + 12√2</text>
<text x="540" y="604" text-anchor="middle" font-weight="bold" font-size="18">R   /   ratio of channel stiffness scales</text>
<text transform="translate(39 323) rotate(-90)" text-anchor="middle" font-size="18" font-weight="bold">w   /   ratio of limiting works</text>
<text x="53" y="640" font-size="16">Inside the shaded region, increasing stiffness gives   fastener → sheet → fastener → sheet.</text>
</g></svg>''')
(Path(__file__).resolve().parents[1]/"docs"/"energy_map_179.svg").write_text("\n".join(svg)+"\n",encoding="utf-8")
