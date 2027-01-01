"""Capitel: fichas a partir de Voluta. Un canto de volutas enlazadas rodea la pieza o su inicial.

SET lleva las piezas de Voluta; SET_EN y SET_ES, las iniciales en inglés y en español, con letra propia.
"""
from geometria import *
from estilos import voluta

CX, CY, R = 500, (TOP+BOTTOM)/2, 436
NAMES = ["king", "queen", "rook", "bishop", "knight", "pawn"]
def pol(r, a): a = math.radians(a); return CX + r*math.cos(a), CY + r*math.sin(a)
def disc(r): return circle(CX, CY, r)
def groove(r, w): return minus(disc(r+w/2), disc(r-w/2))

# ---------- canto ----------
Hh, Q = 350, .5523
def polar(u, v, r0, a0): return pol(r0+v, a0 - math.degrees(u/(r0+40)))
def wave(r0, h, n, w):
    """Banda de volutas enlazadas (onda de capitel), n por vuelta."""
    L = 2*math.pi*(r0+40)/n; k, j = L/178, h/76
    c = [(0,0),(62,0),(66,76),(118,76),(148,76),(164,58),(164,40),(164,20),(148,10),(132,10),(114,10),(106,24),(106,36)]
    out = []
    for i in range(n):
        q = [polar(x*k, y*j, r0, 90 - 360*i/n) for x, y in c]
        f = lambda p: f"{p[0]:.1f} {p[1]:.1f}"
        d = "M"+f(q[0]) + "".join("C"+" ".join(f(p) for p in q[m:m+3]) for m in range(1, 13, 3))
        out += [stroked(P(d), w, pathops.LineCap.ROUND_CAP), circle(*polar(122*k, 38*j, r0, 90-360*i/n), w*.95)]
    return union(*out)
# ---------- letras ----------
def stem(x, hw=36, y0=0, y1=Hh, s=32, bot=True, top=True):
    """Asta con perfil de fuste: recta y abierta en trompa hacia los remates."""
    o = rect(x-hw, y0, x+hw, y1)
    for on, y, v in ((bot, y0, 1), (top, y1, -1)):
        if on: o = union(o, P(f"M{x-hw-s} {y}L{x+hw+s} {y}L{x+hw+s} {y+v*15}C{x+hw+s*.35} {y+v*20} {x+hw} {y+v*44} {x+hw} {y+v*78}"
                              f"L{x-hw} {y+v*78}C{x-hw} {y+v*44} {x-hw-s*.35} {y+v*20} {x-hw-s} {y+v*15}Z"))
    return o
def curl(x, y, r, f, v=-1, w=25):
    """Voluta con ojo: nace en (x, y), avanza hacia f (±1) y se enrosca hacia v (-1 abajo, 1 arriba)."""
    cx, cy, d = x, y+v*r, f"M{x} {y}"
    dirs = [(0,-v),(f,0),(0,v),(-f,0)]
    for i in range(4):
        (ax, ay), (bx, by) = dirs[i%4], dirs[(i+1)%4]
        p = lambda a, b: f"{cx+a*r:.1f} {cy+b*r:.1f}"
        d += f"C{p(ax+Q*bx, ay+Q*by)} {p(bx+Q*ax, by+Q*ay)} {p(bx, by)}"
        m = r*.76; cx, cy, r = cx+(r-m)*bx, cy+(r-m)*by, m
    return union(line(d, w, True), circle(cx, cy, r+w*.18))
def bowl(x, y0, y1, far, t, th=25, s=62):
    """Panza contrastada desde el asta."""
    o = lambda a, b, m, sx: P(f"M{x} {b}L{x+sx} {b}C{x+sx+(m-sx)/.75} {b} {x+sx+(m-sx)/.75} {a} {x+sx} {a}L{x} {a}Z")
    return minus(o(y0, y1, far, s), o(y0+th, y1-th, far-t, s-6))
def oval(rx, ry, cy):
    k = .5523
    return P(f"M{-rx} {cy}C{-rx} {cy-ry*k} {-rx*k} {cy-ry} 0 {cy-ry}C{rx*k} {cy-ry} {rx} {cy-ry*k} {rx} {cy}C{rx} {cy+ry*k} {rx*k} {cy+ry} 0 {cy+ry}C{-rx*k} {cy+ry} {-rx} {cy+ry*k} {-rx} {cy}Z")
def bar(x0, x1, y): return rect(min(x0,x1), y-12.5, max(x0,x1), y+12.5)
def flag(x, y=Hh-12.5, run=72, r=40): return union(bar(x, x-run, y), curl(x-run, y, r, -1))
def foot(x, y=0, hw=54): return rect(x-hw, y, x+hw, y+16)
def leg(x, y): return union(taper(((x, y), (x+62, y-26), (x+44, 14), (x+128, 13)), 0, 1, 76, 26), curl(x+127, 12.5, 33, 1, 1))
def glyph(c):
    T = Hh-12.5
    if c == "P": return union(stem(0, top=False), flag(0), bowl(0, 150, Hh, 176, 74))
    if c == "R": return union(stem(0, top=False), flag(0), bowl(0, 164, Hh, 170, 72), leg(72, 172))
    if c == "B": return union(stem(0, top=False, bot=False), flag(0), bar(-62, 0, 12.5), bowl(0, 186-12, Hh, 160, 70), bowl(0, 0, 186+12, 186, 76))
    if c == "D": return union(stem(0, top=False, bot=False), flag(0), bar(-62, 0, 12.5), bowl(0, 0, Hh, 222, 78, s=40))
    if c == "T": return union(stem(0, top=False), bar(-98, 98, T), curl(-98, T, 48, -1), curl(98, T, 48, 1))
    if c == "K": return union(stem(0), taper(((20, 150), (104, 186), (78, T), (150, T)), 0, 1, 40, 25), curl(149, T, 38, 1), leg(84, 206))
    if c in "QC":
        o = minus(oval(170, 180, Hh/2), oval(92, 155, Hh/2)); y = Hh/2+180-12.5; z = Hh/2-180+12.5
        if c == "Q": return union(o, taper(((-30, 52), (50, 96), (44, -44), (136, -44)), 0, 1, 30, 30), curl(135, -44, 32, 1, 1))
        return union(inter(o, rect(-400, -50, 6, 500)), bar(0, 58, y), curl(58, y, 46, 1), taper(((0, z), (70, z), (118, z+22), (146, z+84)), 0, 1, 25, 20))
    if c == "N":
        b = 120
        return union(rect(-b-17, 0, -b+17, Hh), rect(b-17, 0, b+17, Hh), foot(-b), foot(b, Hh-16), P(f"M{-b-17} {Hh}L{-b+66} {Hh}L{b+17} 0L{b-54} 0Z"), flag(-b, run=34, r=36))
    if c == "A":
        b = 150
        return union(P(f"M{-b-12} 0L{-b+18} 0L16 {Hh}L-16 {Hh}Z"), P(f"M{b-50} 0L{b+34} 0L34 {Hh}L-50 {Hh}Z"), bar(-95, 90, 118), foot(-b+4, hw=50), foot(b-8, hw=76), flag(-20, run=52, r=36))
def letra(c, s=1):
    g = glyph(c); x0, _, x1, _ = g.bounds
    return move(g, a=s, d=s, x=CX-s*(x0+x1)/2 - (8 if c == "Q" else 0), y=CY-s*Hh/2 + (24 if c == "Q" else 0))

# ---------- fichas ----------
def pieza(n, s=.56):
    p = voluta.SET[n]["open"]; x0, y0, x1, y1 = p.bounds
    if n == "pawn": s *= 1.12
    return move(p, a=s, d=s, x=CX-s*((x0+x1)/2 if n == "knight" else 500), y=CY-s*(y0+y1)/2)
BODY, EDGE_LINE = disc(R), union(wave(337, 52, 14, 14), groove(333, 14))
RIM, FIELD, BAND = ring(BODY, 24), inner(BODY), minus(disc(424), disc(333))
def ficha(sym, light=None):
    """La figura va en tinta sobre la ficha blanca y calada en la negra (light, si allí es distinta)."""
    marks = union(EDGE_LINE, light or sym)
    return dict(white=union(RIM, EDGE_LINE, sym), black=minus(BODY, marks), body=minus(FIELD, marks), sil=BODY, shade=BAND)

# El recorte es mínimo para no empastar las volutas del rey y la dama; compensa la escala.
SET = {n: ficha(pieza(n), clara(pieza(n), .95, .8)) for n in NAMES}
SET_EN = {n: ficha(letra(c, 1.14)) for n, c in zip(NAMES, "KQRBNP")}
SET_ES = {n: ficha(letra(c, 1.14)) for n, c in zip(NAMES, "RDTACP")}
