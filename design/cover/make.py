"""Strata cover: a section drawing whose units become the Harris matrix beside it.

python make.py W H OUT.html   (1500x1000 for Devpost, 1280x640 for GitHub, 1200x630 for og:image)
"""

import math
import random
import sys

W, H, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
WIDE = W / H > 1.75                      # banner layouts: 1280x640, 1200x630
rnd = random.Random(7)

INK, INK2, INK3 = "#ece4d6", "#b9ae9d", "#8a8073"
BG, CARD, RULE = "#1b1916", "#221f1b", "#3d3730"
ERR, EDGE, STROKE = "#f0806f", "#8d8274", "#6d6458"
PER = {"top": "#7a6f64", "eia": "#7d6a9e", "mba": "#5d7d9a", "eba": "#5f8a6e", "eb1": "#8a9a5b",
       "lc5": "#cf9d4f", "lc": "#b5763f", "ub": "#8c5a3c"}

# ------------------------------------------------------------------ layout --
if WIDE:
    S = H / 760                           # matrix scale
    sec_x1, sec_top = W * 0.52, H * 0.50
    mat_x0, mat_x1, mat_y0, mat_y1 = W * 0.665, W * 0.905, H * 0.125, H * 0.885
    title = dict(x=W * 0.055, y=H * 0.215, size=H * 0.155, sub=H * 0.052, tag=H * 0.030)
else:
    S = 1
    sec_x1, sec_top = 760, 455
    mat_x0, mat_x1, mat_y0, mat_y1 = 840, 1430, 150, 910
    title = dict(x=92, y=205, size=122, sub=40, tag=21)

out = []
add = out.append

# --------------------------------------------------------------- section ----
def wave(base, a1, f1, p1, a2, f2, p2):
    return lambda x: base + a1 * math.sin(x / f1 + p1) + a2 * math.sin(x / f2 + p2)

sh = H - sec_top                         # section height
fr = [0, .085, .205, .335, .445, .575, .715]        # boundaries as fractions of the section height
names = ["top", "eia", "eba", "eb1", "lc5", "lc", "ub"]
bounds = []
for i, f in enumerate(fr):
    base = sec_top + 18 + f * sh
    bounds.append(wave(base, 5 + rnd.random() * 4, 60 + rnd.random() * 50, rnd.random() * 6,
                       2.5 + rnd.random() * 2, 17 + rnd.random() * 9, rnd.random() * 6))
# order of units under the topsoil: 5 (MBA), 6/7 (EBA), 8 (EB I), 9 (LC V), 10/11 (LC), 12 (Ubaid)
layers = [("top", 1), ("mba", 5), ("eba", 6), ("eb1", 8), ("lc5", 9), ("lc", 10), ("ub", 12)]

X0, X1 = -20, sec_x1 + 20
xs = list(range(int(X0), int(X1) + 1, 8))
wall_x0, wall_x1 = sec_x1 * 0.17, sec_x1 * 0.31
ground0 = bounds[0]
def ground(x):
    bump = 20 * math.exp(-((x - (wall_x0 + wall_x1) / 2) / ((wall_x1 - wall_x0) * 0.75)) ** 2)
    return ground0(x) - bump
bnd = [ground] + bounds[1:] + [lambda x: H + 30]

def poly(top, bottom, x0=X0, x1=X1):
    pts = [(x, top(x)) for x in xs if x0 <= x <= x1] + [(x, bottom(x)) for x in reversed(xs) if x0 <= x <= x1]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def line(fn, x0=X0, x1=X1):
    return "M" + " L".join(f"{x:.1f},{fn(x):.1f}" for x in xs if x0 <= x <= x1)

add('<defs>')
add(f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="{(sec_x1 - 170) / sec_x1:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
add(f'<mask id="secmask" maskUnits="userSpaceOnUse" x="0" y="0" width="{sec_x1 + 30}" height="{H}"><rect x="-30" y="0" width="{sec_x1 + 30}" height="{H}" fill="url(#fade)"/></mask>')
add(f'<pattern id="dots" width="{22*S}" height="{22*S}" patternUnits="userSpaceOnUse"><circle cx="{2*S}" cy="{2*S}" r="{1.1*S}" fill="#2f2a25"/></pattern>')
add(f'<radialGradient id="glow" cx="{(mat_x0 + mat_x1) / 2 / W:.3f}" cy="0.5" r="0.55"><stop offset="0" stop-color="#2a2420" stop-opacity="1"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>')
add(f'<radialGradient id="mfade" cx="0.5" cy="0.5" r="0.6"><stop offset="0.55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
add(f'<mask id="gridmask"><rect x="{mat_x0 - 80*S}" y="0" width="{W}" height="{H}" fill="url(#mfade)"/></mask>')
# clip paths of each layer
for i, (p, unit) in enumerate(layers):
    add(f'<clipPath id="L{i}"><polygon points="{poly(bnd[i], bnd[i + 1])}"/></clipPath>')
add('</defs>')

add(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
add(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
add(f'<rect x="{mat_x0 - 80*S}" y="0" width="{W - mat_x0 + 80*S}" height="{H}" fill="url(#dots)" mask="url(#gridmask)"/>')

sec = []
put = sec.append
def texture(i, kind, n, color, size=1.0):
    put(f'<g clip-path="url(#L{i})">')
    top, bot = bnd[i], bnd[i + 1]
    for _ in range(n):
        x = rnd.uniform(X0, X1)
        y = rnd.uniform(top(x), min(bot(x), H))
        s = size * rnd.uniform(.7, 1.4)
        if kind == "dot":
            put(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.3*s:.1f}" fill="{color}"/>')
        elif kind == "dash":
            put(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + 9*s:.1f}" y2="{y + rnd.uniform(-.6, .6):.1f}" stroke="{color}" stroke-width="1.2" stroke-linecap="round"/>')
        elif kind == "diag":
            put(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + 6*s:.1f}" y2="{y - 6*s:.1f}" stroke="{color}" stroke-width="1.1" stroke-linecap="round"/>')
        elif kind == "root":
            put(f'<path d="M{x:.1f},{y:.1f} q{rnd.uniform(-3,3):.1f},{6*s:.1f} {rnd.uniform(-2,2):.1f},{13*s:.1f}" stroke="{color}" stroke-width="1" fill="none" stroke-linecap="round"/>')
        elif kind == "pebble":
            put(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{4*s:.1f}" ry="{2.6*s:.1f}" transform="rotate({rnd.uniform(-30,30):.0f} {x:.1f} {y:.1f})" fill="none" stroke="{color}" stroke-width="1.1"/>')
        elif kind == "stone":
            put(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{11*s:.1f}" ry="{7*s:.1f}" transform="rotate({rnd.uniform(-25,25):.0f} {x:.1f} {y:.1f})" fill="#00000022" stroke="{color}" stroke-width="1.2"/>')
    put('</g>')

for i, (p, unit) in enumerate(layers):
    put(f'<polygon points="{poly(bnd[i], bnd[i + 1])}" fill="{PER[p]}" fill-opacity="{.50 if i else .55}"/>')
area = sec_x1 * sh / 1000
texture(0, "root", int(26 * area / 330), "#c9bba6", .9)
texture(0, "dot", int(40 * area / 330), "#d8ccb8", .7)
texture(1, "dot", int(120 * area / 330), "#cdd8e4", .8)
texture(2, "dash", int(120 * area / 330), "#d5e6da", 1)
texture(3, "pebble", int(70 * area / 330), "#e4ebcf", 1)
texture(4, "dot", int(170 * area / 330), "#f3dfb8", .9)
texture(5, "diag", int(150 * area / 330), "#f0cfa8", 1)
texture(6, "stone", int(30 * area / 330), "#d9b49b", 1)

# 7: a hearth lens in layer 6
lx0, lx1 = sec_x1 * 0.40, sec_x1 * 0.60
l_top = lambda x: bnd[2](x) + 0.035 * sh
l_bot = lambda x: l_top(x) + 0.075 * sh * math.sin(math.pi * min(max((x - lx0) / (lx1 - lx0), 0), 1)) ** 0.8
lens = poly(l_top, l_bot, lx0, lx1)
put(f'<polygon points="{lens}" fill="#3a2f28" stroke="{INK}" stroke-opacity=".55" stroke-width="1.3"/>')
put(f'<clipPath id="lens"><polygon points="{lens}"/></clipPath><g clip-path="url(#lens)">')
for _ in range(90):
    x = rnd.uniform(lx0, lx1); y = rnd.uniform(l_top(x), l_bot(x))
    put(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(.8, 2.2):.1f}" fill="{rnd.choice(["#111", "#0d0c0b", "#c46a4a", "#e0995e"])}"/>')
put('</g>')

# 10 | 11: two deposits side by side
div_top, div_bot = sec_x1 * 0.55, sec_x1 * 0.47
put(f'<clipPath id="L11"><polygon points="{div_top:.1f},{bnd[5](div_top) - 2:.1f} {X1},{bnd[5](X1) - 2:.1f} {X1},{bnd[6](X1) + 2:.1f} {div_bot:.1f},{bnd[6](div_bot) + 2:.1f}"/></clipPath>')
put(f'<g clip-path="url(#L5)"><g clip-path="url(#L11)"><rect x="{div_bot - 10}" y="{sec_top}" width="{X1}" height="{sh}" fill="#e7b981" fill-opacity=".22"/>')
for k in range(0, int(sh), 7):
    put(f'<line x1="{div_bot - 30}" y1="{sec_top + k}" x2="{X1}" y2="{sec_top + k}" stroke="#f0cfa8" stroke-opacity=".25" stroke-width="1"/>')
put('</g></g>')
put(f'<line x1="{div_top:.1f}" y1="{bnd[5](div_top):.1f}" x2="{div_bot:.1f}" y2="{bnd[6](div_bot):.1f}" stroke="{INK}" stroke-opacity=".55" stroke-width="1.3"/>')

# 4 cuts 5 and 6; 3 fills it
px0, px1 = sec_x1 * 0.66, sec_x1 * 0.86
deep = bnd[2]((px0 + px1) / 2) + 0.07 * sh
def pit_bottom(x):
    t = (x - px0) / (px1 - px0)
    return bnd[1](x) + (deep - bnd[1](x)) * math.sin(math.pi * min(max(t, 0), 1)) ** 0.55
pit_pts = [(x, bnd[1](x)) for x in xs if px0 <= x <= px1]
pit_d = "M" + " L".join(f"{x:.1f},{pit_bottom(x):.1f}" for x in [px0 + (px1 - px0) * k / 40 for k in range(41)])
fill_poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pit_pts) + " " + " ".join(
    f"{x:.1f},{pit_bottom(x):.1f}" for x in [px1 - (px1 - px0) * k / 40 for k in range(41)])
put(f'<polygon points="{fill_poly}" fill="#4b3f58"/>')
put(f'<clipPath id="pit"><polygon points="{fill_poly}"/></clipPath><g clip-path="url(#pit)">')
for _ in range(110):
    x = rnd.uniform(px0, px1); y = rnd.uniform(bnd[1](x), pit_bottom(x))
    if y < pit_bottom(x):
        put(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(.8, 2.4):.1f}" fill="{rnd.choice(["#a99bbd", "#6f5f86", "#d9cfe6"])}" fill-opacity=".8"/>')
put('</g>')

# boundaries
for i in range(1, len(bnd) - 1):
    put(f'<path d="{line(bnd[i])}" fill="none" stroke="{INK}" stroke-opacity=".5" stroke-width="1.3"/>')
put(f'<path d="{line(ground)}" fill="none" stroke="{INK}" stroke-opacity=".85" stroke-width="2"/>')
put(f'<path d="{pit_d}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 4"/>')

# 2: a wall on 5, under the topsoil
course_h = 0.034 * sh
for c in range(3):
    x = wall_x0 - (c % 2) * course_h * 0.9
    while x < wall_x1:
        w = rnd.uniform(1.6, 2.6) * course_h
        w = min(w, wall_x1 - x)
        if w > course_h * 0.8:
            yb = bnd[1](x + w / 2) - c * course_h
            put(f'<rect x="{x + 1:.1f}" y="{yb - course_h + 1:.1f}" width="{w - 2:.1f}" height="{course_h - 2:.1f}" rx="3" fill="#9a8e80" stroke="{BG}" stroke-width="1.2"/>')
        x += w

def tag(x, y, n, leader=None):
    s = max(S, .8)
    if leader:
        put(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{leader[0]:.1f}" y2="{leader[1]:.1f}" stroke="{INK}" stroke-width="1"/>')
    w = (13 + 9 * len(str(n))) * s
    put(f'<rect x="{x - w/2:.1f}" y="{y - 11*s:.1f}" width="{w:.1f}" height="{22*s:.1f}" rx="3" fill="{BG}" fill-opacity=".9" stroke="{INK2}" stroke-width="1"/>')
    put(f'<text x="{x:.1f}" y="{y + 4.6*s:.1f}" text-anchor="middle" font-family="DejaVu Sans Mono" font-size="{13*s:.1f}" fill="{INK}">{n}</text>')

mid = lambda i, x: (bnd[i](x) + bnd[i + 1](x)) / 2
tag(sec_x1 * .48, mid(0, sec_x1 * .48) + 2, 1)
tag((wall_x0 + wall_x1) / 2, bnd[1]((wall_x0 + wall_x1) / 2) - course_h * 1.5, 2)
tag((px0 + px1) / 2, (bnd[1]((px0 + px1) / 2) + deep) / 2 - 4, 3)
tag(px0 - 34 * max(S, .8), deep - 0.01 * sh, 4, leader=(px0 + (px1 - px0) * .10, pit_bottom(px0 + (px1 - px0) * .10)))
tag(sec_x1 * .14, mid(1, sec_x1 * .14), 5)
tag(sec_x1 * .17, mid(2, sec_x1 * .17), 6)
tag((lx0 + lx1) / 2, (l_top((lx0 + lx1) / 2) + l_bot((lx0 + lx1) / 2)) / 2, 7)
tag(sec_x1 * .30, mid(3, sec_x1 * .30), 8)
tag(sec_x1 * .22, mid(4, sec_x1 * .22), 9)
tag(sec_x1 * .26, mid(5, sec_x1 * .26), 10)
tag(sec_x1 * .70, mid(5, sec_x1 * .70), 11)
tag(sec_x1 * .40, min(mid(6, sec_x1 * .40), H - 60 * S), 12)
# scale bar
sb_x, sb_y = 40 * S if WIDE else 44, H - 30 * max(S, .8)
put(f'<g font-family="DejaVu Sans Mono" font-size="{11*max(S,.8):.1f}" fill="{INK}">'
    f'<rect x="{sb_x}" y="{sb_y - 6}" width="{50*max(S,.8):.1f}" height="6" fill="{INK}"/><rect x="{sb_x + 50*max(S,.8):.1f}" y="{sb_y - 6}" width="{50*max(S,.8):.1f}" height="6" fill="none" stroke="{INK}"/>'
    f'<text x="{sb_x}" y="{sb_y + 14*max(S,.8):.1f}">0</text><text x="{sb_x + 100*max(S,.8):.1f}" y="{sb_y + 14*max(S,.8):.1f}" text-anchor="middle">1 m</text></g>')

add(f'<g mask="url(#secmask)">{"".join(sec)}</g>')

# ---------------------------------------------------------------- matrix ----
rows = 9
ry = lambda r: mat_y0 + (mat_y1 - mat_y0) * r / (rows - 1)
cx = lambda c: mat_x0 + (mat_x1 - mat_x0) * c
nodes = {1: (0, .5, "top"), 2: (1, .2, "eia"), 3: (1, .8, "eia"), 4: (2, .8, "eia"), 5: (3, .5, "mba"),
         6: (4, .2, "eba"), 7: (4, .8, "eba"), 8: (5, .5, "eb1"), 9: (6, .5, "lc5"),
         10: (7, .2, "lc"), 11: (7, .8, "lc"), 12: (8, .5, "ub")}
edges = [(1, 2), (1, 3), (3, 4), (4, 5), (2, 5), (5, 6), (5, 7), (6, 8), (7, 8), (8, 9), (9, 10), (9, 11), (10, 12), (11, 12)]
nw, nh = 92 * S, 38 * S
pos = {n: (cx(c), ry(r)) for n, (r, c, _) in nodes.items()}

m = []
# period bands behind rows
for n, (r, c, p) in nodes.items():
    pass
for a, b in edges:
    (x1, y1), (x2, y2) = pos[a], pos[b]
    y1 += nh / 2; y2 -= nh / 2
    k = (y2 - y1) * .5
    m.append(f'<path d="M{x1:.1f},{y1:.1f} C{x1:.1f},{y1 + k:.1f} {x2:.1f},{y2 - k:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{EDGE}" stroke-width="{1.8*S:.2f}"/>')
# the contested claim: a record puts 9 above 6
(x9, y9), (x6, y6) = pos[9], pos[6]
sx, sy = x9 - nw / 2, y9
ex, ey = x6 - nw * .18, y6 + nh / 2
m.append(f'<path d="M{sx:.1f},{sy:.1f} C{sx - 120*S:.1f},{sy:.1f} {ex - 70*S:.1f},{ey + 120*S:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{ERR}" stroke-width="{2*S:.2f}" stroke-dasharray="{7*S:.1f} {5*S:.1f}"/>')
for n, (x, y) in pos.items():
    r, c, p = nodes[n]
    flagged = n in (6, 9)
    m.append(f'<g><rect x="{x - nw/2:.1f}" y="{y - nh/2:.1f}" width="{nw:.1f}" height="{nh:.1f}" rx="{5*S:.1f}" fill="{CARD}" stroke="{ERR if flagged else STROKE}" stroke-width="{(2.2 if flagged else 1.3)*S:.2f}"/>'
             f'<rect x="{x - nw/2 + 1.5*S:.1f}" y="{y - nh/2 + 1.5*S:.1f}" width="{7*S:.1f}" height="{nh - 3*S:.1f}" rx="{2*S:.1f}" fill="{PER[p]}"/>'
             f'<text x="{x + 3*S:.1f}" y="{y + 5.5*S:.1f}" text-anchor="middle" font-family="DejaVu Sans Mono" font-size="{16*S:.1f}" fill="{INK}">{n}</text></g>')
# callout
cx0 = (x6 - nw / 2) - 150 * S if not WIDE else x6 - nw / 2 - 140 * S
cy0 = (y6 + y9) / 2 - 6 * S
m.append(f'<g font-size="{13*S:.1f}"><text x="{cx0:.1f}" y="{cy0:.1f}" font-family="DejaVu Sans Mono" font-weight="bold" fill="{ERR}">! conflicting</text>'
         f'<text x="{cx0:.1f}" y="{cy0 + 19*S:.1f}" font-family="Lato" fill="{INK2}">6 and 9: each is</text>'
         f'<text x="{cx0:.1f}" y="{cy0 + 37*S:.1f}" font-family="Lato" fill="{INK2}">recorded above</text>'
         f'<text x="{cx0:.1f}" y="{cy0 + 55*S:.1f}" font-family="Lato" fill="{INK2}">the other</text></g>')
add("".join(m))
# query in the corner
qy = mat_y0 - 62 * S if not WIDE else H * 0.035
add(f'<text x="{W - 60*S:.1f}" y="{qy + 8*S:.1f}" text-anchor="end" font-family="DejaVu Sans Mono" font-size="{13.5*S:.1f}" fill="{INK3}">'
    f'MATCH p = (c:Context)-[:ABOVE*]-&gt;(c) RETURN p</text>')

# ----------------------------------------------------------------- title ----
tx, ty, ts = title["x"], title["y"], title["size"]
bar_w, bar_h, gap = ts * .40, ts * .095, ts * .045
by0 = ty - ts * .70
for k, col in enumerate(["#b5763f", "#8a9a5b", "#5d7d9a"]):
    add(f'<rect x="{tx:.1f}" y="{by0 + k * (bar_h + gap):.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="{bar_h*.18:.1f}" fill="{col}"/>')
add(f'<text x="{tx + bar_w + ts * .16:.1f}" y="{ty:.1f}" font-family="StrataSerif" font-weight="600" font-size="{ts:.1f}" fill="{INK}" letter-spacing="{ts*.005:.1f}">Strata</text>')
add(f'<text x="{tx:.1f}" y="{ty + title["sub"] * 1.55:.1f}" font-family="StrataSerif" font-style="italic" font-size="{title["sub"]:.1f}" fill="{INK2}">An excavation as one graph</text>')
tag_lines = (["Harris matrices from any recording system, checked for",
              "contradictions in Relate and explored in your browser,",
              "by you or by an AI agent."] if not WIDE else
             ["Harris matrices from any recording system,",
              "checked for contradictions in Relate,",
              "explored in your browser, by you or an AI agent."])
ty2 = ty + title["sub"] * 1.55 + title["tag"] * 2.4
for k, t in enumerate(tag_lines):
    add(f'<text x="{tx:.1f}" y="{ty2 + k * title["tag"] * 1.5:.1f}" font-family="Lato" font-size="{title["tag"]:.1f}" fill="{INK2}">{t}</text>')
# footer
add(f'<text x="{W - 60*S if not WIDE else W - 26*S:.1f}" y="{H - 30*S if not WIDE else H - 18*S:.1f}" text-anchor="end" font-family="DejaVu Sans Mono" font-size="{14*S:.1f}" fill="{INK3}">github.com/openhistorymap/strata</text>')

FONTS = "".join(f"@font-face{{font-family:'{fam}';src:url('fonts/{f}');font-weight:{w};font-style:{st}}}" for fam, f, w, st in [
    ("StrataSerif", "SourceSerif4.ttf", "200 900", "normal"), ("StrataSerif", "SourceSerif4-Italic.ttf", "200 900", "italic"),
    ("Lato", "Lato-Regular.ttf", 400, "normal"), ("Lato", "Lato-Semibold.ttf", 600, "normal"),
    ("DejaVu Sans Mono", "DejaVuSansMono.ttf", 400, "normal"), ("DejaVu Sans Mono", "DejaVuSansMono-Bold.ttf", 700, "normal")])
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(out)}</svg>'
open(OUT, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}html,body{{margin:0;background:{BG}}}svg{{display:block}}</style></head><body>{svg}</body></html>")
open(OUT.replace(".html", ".svg"), "w").write(svg)
