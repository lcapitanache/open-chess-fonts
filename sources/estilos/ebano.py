"""Ébano: juego torneado de madera. Piezas limpias y un caballo de crin recortada en bloques."""
import math
from geometria import *
from estilos.perspectiva import perspectiva

W = 29                       # contorno de las blancas
LW, LB = 21, 18              # líneas interiores: en las negras van más finas, porque el blanco sobre negro engorda
FOOT = 134                   # altura de la peana
IN = FOOT - 12

def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def base(hw): return [pill(hw-38, 55, FOOT), pill(hw, 0, 78)]
def rule(y, hw): return line(f"M{500-hw} {y}L{500+hw} {y}", LB, True)
def soft(p, r):
    q = inset(p, r); return union(q, stroked(q, 2*r))
def neck(hw, top, y):
    return sym(f"M499 {IN}L{500+hw} {IN}L{500+hw} {FOOT}C{500+hw*.5+top*.5:.0f} {FOOT+(y-FOOT)*.3:.0f} {500+top} {FOOT+(y-FOOT)*.6:.0f} {500+top} {y}L499 {y}Z")
def blanca(parts, **k):
    for e in (0, .3, -.3, .6):      # skia falla con algunas coincidencias exactas: se reintenta con otro hueco
        try: return compose(parts, w=W, gap=20+e, round=True, **k)
        except Exception as x: error = x
    raise error
def C(parts, hw, shaft, white=(), black=(), solid=(), rules=(), collar=None, k=1, bead=(), **kw):
    """La negra es la silueta de la blanca con las mismas líneas vaciadas. k ajusta la altura por encima de la peana
    sin cambiar el grosor de filetes (rules) y collarines (collar: semiancho, centro y filetes de arriba y abajo)."""
    at = lambda y: FOOT + (y-FOOT)*k
    rules = [(at(y), hw1) for y, hw1 in rules]
    parts, white, black, solid = ([move(p, d=k, y=FOOT*(1-k)) for p in ps] for ps in (parts, white, black, solid))
    if collar:
        c, y = collar[0], at(collar[1]); solid.append(pill(c, y-26, y+26)); rules += [(y+35, collar[2]), (y-35, collar[3])]
    black += [rule(*q) for q in rules]
    r = blanca([*bead, *parts, *base(hw)], cuts=white, solid=solid, **kw)
    lines = union(*black, rule(146, shaft), rule(71, hw-74))
    b = minus(r["sil"], lines)
    return dict(r, black=b, open=b, body=minus(inner(r["sil"]), lines))

# --- Caballo -------------------------------------------------------------------------------------------------
def bez(c, t):
    while len(c) > 1: c = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t) for a, b in zip(c, c[1:])]
    return c[0]
CREST = [((352, 742), (420, 836), (540, 866), (640, 808)), ((640, 808), (740, 750), (786, 610), (748, 476)), ((748, 476), (714, 356), (688, 290), (716, 160))]
PTS = [bez(c, i/200) for c in CREST for i in range(200)] + [CREST[-1][-1]]
LEN = [0]
for a, b in zip(PTS, PTS[1:]): LEN.append(LEN[-1] + math.dist(a, b))
def reach(x): return next(s for s, p in zip(LEN, PTS) if p[0] >= x)
END = next(s for s, p in zip(LEN, PTS) if s > 500 and p[1] <= 196)
def off(s, h):
    """Punto a la distancia s sobre la línea de la crin, separado h hacia fuera."""
    i = min(max(1, next((k for k, v in enumerate(LEN) if v >= s), len(LEN)-1)), len(LEN)-2)
    (x0, y0), (x1, y1) = PTS[i-1], PTS[i+1]; d = math.dist((x0, y0), (x1, y1))
    return PTS[i][0] - (y1-y0)/d*h, PTS[i][1] + (x1-x0)/d*h
def block(s0, s1, h0, h1, flare=3):
    a = [off(s0+(s1-s0)*k/30, h0) for k in range(31)]
    b = [off(s0-flare+(s1-s0+2*flare)*k/30, h1) for k in range(31)]
    return P("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in a+b[::-1]) + "Z")
def crest(s0, s1, h, w): return line("M" + "L".join("%.1f %.1f" % off(s0+(s1-s0)*k/80, h) for k in range(81)), w, True)
def stroke(w, *c): return union(taper(c, 0, .5, w, w*.8), taper(c, .5, 1, w*.8, w*.6), circle(*c[0], w/2))

def knight():
    f = lambda q: " ".join(f"{x} {y}" for x, y in q)
    head = P("M324 138C256 204 258 296 316 360C376 426 462 470 496 552C452 550 424 532 396 506C380 486 394 468 378 452C356 442 330 440 308 410"
             "C292 402 282 416 288 432L320 500C310 512 298 508 290 498L246 434C212 450 190 496 192 540C228 602 290 650 352 742"
             + "".join("C"+f(c[1:]) for c in CREST) + "L716 138Z")
    ear = P("M462 744C452 802 502 858 590 888C612 838 594 772 540 738C516 726 478 726 462 744Z")
    h, gap, s0 = 92, 26, 6                       # crin: un bloque largo al frente y tres iguales detrás
    w0 = reach(652) - s0; w1 = (END-s0-w0-3*gap)/3
    mane = [soft(block(z, z+w, -36, h), 6) for z, w in [(s0, w0)] + [(s0+w0+gap+k*(w1+gap), w1) for k in range(3)]]
    brow, jaw = ((354, 664), (374, 730), (426, 740), (488, 664)), ((496, 552), (560, 512), (624, 596), (576, 704))
    def lines(w):
        return [drop(236, 520, 12 if w == LW else 11, 264, 556), move(circle(403, 688, 26 if w == LW else 24.5), d=1/k, y=688*(1-1/k)),
                union(taper(brow, .5, 1, w, w*.5), taper(brow[::-1], .5, 1, w, w*.5)),
                stroke(w, (314, 574), (340, 604), (368, 620), (404, 626)), stroke(w, (562, 480), (490, 426), (430, 368), (404, 298))]
    k = (812-FOOT)/(842+h-150)
    def fit(ps): return [move(p, d=k, x=-8, y=IN-150*k) for p in ps]
    # la oreja de la negra es el contorno de la blanca hecho línea, y la crin se une a ella
    e0 = inset(ear, 5); around = minus(rect(0, 0, 1000, 1000), inset(ear, 9))
    black = lines(LB) + [minus(e0, inset(e0, LB)),
        inter(crest(34, reach(640), -12, LB), inter(around, rect(0, 0, 545, 1000))), inter(crest(reach(600), END-34, -37, LB), around),
        union(taper(jaw, .15, .5, LB, LB*.85), taper(jaw, .5, 1, LB*.85, LB*.5), circle(*bez(jaw, .15), LB/2))]
    return C(fit([*mane, head, ear]), 322, 182, fit(lines(LW)), fit(black),
             wcuts=fit([union(taper(jaw, 0, .5, W, LW*.9), taper(jaw, .5, 1, LW*.9, LW*.5))]))

# --- Las demás piezas ----------------------------------------------------------------------------------------
NOTCH = union(*(union(rect(x-28, 670, x+28, 900), circle(x, 670, 28)) for x in (408, 592)))
SLOT = move(union(rect(-31, 0, 31, 500), circle(0, 0, 31)), a=.906, b=.423, c=-.423, d=.906, x=468, y=520)
MITRE = sym("M499 286L628 286C732 360 754 474 696 578C648 664 560 696 540 772L499 772Z")
CORONET = sym("M499 262L660 262C684 392 752 516 860 616C806 636 752 612 716 572C692 638 628 652 590 590C568 636 536 652 499 652Z")
CUP = sym("M499 262L654 262C670 394 716 500 794 580L499 680Z")
def cross(n, a, h, t, c=794):
    """Cruz patada. n: medio grosor en el cruce; a, h: alcance y media altura de los brazos; t: medio ancho arriba."""
    return sym(f"M499 902L{500+t} 902C{500+t-12} 880 {502+n} {c+n+16} {500+n} {c+n}C{518+n} {c+n+2} {500+a-22} {c+h-8} {500+a} {c+h}L{500+a} {c-h}"
               f"C{500+a-22} {c-h+8} {518+n} {c-n-2} {500+n} {c-n}C{502+n} {c-n-16} {500+n+9} 660 {500+n+17} 640L499 640Z")
BEAD = 64                    # bolita del alfil y de la dama

def king(top):
    return C([neck(214, 184, 256), top, soft(CUP, 5)], 330, 178, k=.906, collar=(222, 252, 126, 152),
             white=[line("M222 566C400 543 600 543 778 566", LW/.906, True)], black=[line("M258 560C420 541 580 541 742 560", LB/.906, True)])

SET = {
 "pawn": C([neck(184, 98, 410)], 256, 148, k=.962, bead=[circle(500, 553, 137)], collar=(172, 412, 46, 64)),
 "rook": C([neck(222, 178, 540), soft(minus(rect(236, 556, 764, 786), NOTCH), 6)], 322, 186, k=.936, rules=[(578, 206), (503, 142)],
           solid=[sym("M499 512L688 512C702 538 726 550 752 568L499 568Z")]),
 "bishop": C([neck(206, 128, 270), soft(move(minus(MITRE, SLOT), d=.92, y=23), 7)], 312, 170, k=.9, bead=[circle(500, 720, BEAD)], collar=(186, 262, 104, 102)),
 "knight": knight(),
 "queen": C([neck(214, 184, 256), circle(500, 616, 144), soft(CORONET, 6)], 330, 178, k=.888, bead=[circle(500, 742, BEAD)], collar=(222, 252, 130, 152),
            black=[line("M416 600C436 636 466 652 500 652C534 652 564 636 584 600", LB/.94, True)]),
 "king": king(cross(45, 120, 62, 70)),
}
# la cruz maciza se ve más pesada que la hueca: la del rey negro va más fina
_b = king(cross(32, 110, 53, 58))
SET["king"].update(black=_b["black"], open=_b["open"], body=_b["body"], bsil=_b["sil"])

# Perspectiva: semiancho a cada altura y fuerza de la curva (1 en la base y los collarines, 0 en las cabezas).
SET = perspectiva(SET, {
 "pawn": (((50, 252), (140, 180), (412, 172)), ((440, 1), (490, 0))),
 "rook": (((50, 320), (146, 220), (500, 190), (580, 250)), ((580, 1), (736, .35))),
 "bishop": (((50, 308), (146, 200), (250, 186)), ((290, 1), (400, 0))),
 "knight": (((50, 320), (146, 215)), ((150, 1), (250, 0))),
 "queen": (((50, 328), (146, 215), (240, 222)), ((280, 1), (400, 0))),
 "king": (((50, 328), (146, 215), (240, 222)), ((280, 1), (400, 0))),
})
