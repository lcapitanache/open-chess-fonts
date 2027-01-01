"""Ébano: juego torneado de madera. Piezas limpias y un caballo de crin recortada en bloques."""
import math
import pathops
from geometria import *
from estilos.perspectiva import perspectiva

W = 29                       # contorno de las blancas
LW, LB = 21, 18              # líneas interiores: en las negras van más finas, porque el blanco sobre negro engorda
FOOT = 134                   # altura de la peana
IN = FOOT - 17

def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def base(hw): return [pill(hw-38, 55, FOOT), pill(hw, 0, 78)]
def rule(y, hw): return line(f"M{500-hw} {y}L{500+hw} {y}", LB, True)
def bajo(y, r, hw):
    """Línea de las negras que sigue por dentro la curva de una bola de centro (500, y) y radio r, igual que su contorno en las blancas."""
    r -= W/2; d = (r*r-hw*hw)**.5; k = 4/3*math.tan(math.asin(hw/r)/2)
    return line(f"M{500-hw} {y-d:.1f}C{500-hw+k*d:.1f} {y-d-k*hw:.1f} {500+hw-k*d:.1f} {y-d-k*hw:.1f} {500+hw} {y-d:.1f}", LB, True)
def soft(p, r):
    q = inset(p, r); return union(q, stroked(q, 2*r))
def neck(hw, top, y):
    return sym(f"M499 {IN}L{500+hw} {IN}L{500+hw} {FOOT}C{500+hw*.5+top*.5:.0f} {FOOT+(y-FOOT)*.3:.0f} {500+top} {FOOT+(y-FOOT)*.6:.0f} {500+top} {y}L499 {y}Z")
def area(p):
    q = pathops.Path(p); q.simplify(fix_winding=True); return abs(q.area)
def limpio(o, parts, w):
    """Ninguna mancha: lejos del contorno de todas las partes no puede quedar tinta."""
    q = o
    for p in parts: q = minus(q, stroked(p, 2*w+12))
    return area(q) < 900
def contorno(p, w):
    """ring comprobado: skia rellena a veces media figura, y basta mover el grosor unas décimas para evitarlo."""
    for d in (0, .1, -.1, .2, -.2, .3, -.3, .45, -.45):
        q = ring(p, w+d, True)
        if limpio(q, [p], w) and area(minus(inter(p, stroked(p, 2*w-3)), q)) < 60: return q
    raise ValueError("contorno roto")
def blanca(parts, wcuts=(), cuts=(), w=W, roce=(W+2, W+2), neto=False, suelo=200):
    """Apila las partes de atrás hacia delante. Cada una lleva su contorno entero por dentro y borra el de detrás donde se tocan,
    así que en cada unión queda una sola línea, del mismo grosor que el contorno. roce: hasta qué distancia borra, la segunda
    parte y las demás; con discos finos ha de ser menor que su hueco. neto: la línea de la cabeza sigue entera bajo el remate
    (bola, gota) y las esquinas entre partes no meten bultos en el blanco, por encima de la altura suelo."""
    for e in (0, .3, -.3, .6):      # skia falla con algunas coincidencias exactas: se reintenta con otro hueco
        try: r = compose(parts, cuts, wcuts=wcuts, w=w, gap=20+e, round=True); break
        except Exception as x: error = x
    else: raise error
    f = lambda p: contorno(p, w); s = r["sil"]; v = []
    x0, y0, x1, y1 = parts[-1].bounds; remate = neto and x1-x0 < 180 and y0 > 560
    for m, d in ((0, 0), (0, .2), (.5, .4), (-.5, .1), (1, .3), (-1, .6), (1.7, .5), (2.6, .25)):    # y a veces devuelve un relleno o un hueco: se comprueba y se prueba otra distancia
        o, borde = f(parts[0]), contorno(s, w-d)
        if neto: borde = inter(borde, union(*map(f, parts)))
        for i, p in enumerate(parts[1:]):
            o = union(minus(o, inset(p, w-1) if remate and i == len(parts)-2 else union(p, stroked(p, 2*(roce[i > 0]+m)))), f(p))
        if neto:                # el hombro del collar va macizo: su franja blanca acaba a la altura en que empieza la parte de encima
            for i, p in enumerate(parts[:-1]):
                y = min(t.bounds[1] for t in parts[i+1:])
                if y > suelo and 0 < p.bounds[3]-y < 50 and not (remate and i == len(parts)-2): o = union(o, minus(inter(p, rect(0, y+.3, 1000, 1000)), union(*parts[i+1:])))
        q, o = o, inter(s, union(borde, o)); v.append(area(o)/area(borde))
        bien = max(area(minus(minus(o, borde), q)), area(minus(borde, o)), area(minus(q, o))) < 100
        if 1 < v[-1] < 2.2 and limpio(o, parts, w) and bien: break
    else: raise ValueError(f"contorno roto: {v}")
    for c in (*cuts, *wcuts): o = union(o, inter(s, c))
    return dict(r, white=o)
def C(parts, hw, shaft, white=(), black=(), rules=(), collar=None, k=1, bead=(), arcos=(), neto=True, **kw):
    """La negra es la silueta de la blanca con las mismas líneas vaciadas. k ajusta la altura por encima de la peana
    sin cambiar el grosor de filetes (rules) y collarines (collar: semiancho, centro y filetes de arriba y abajo)."""
    at = lambda y: FOOT + (y-FOOT)*k
    rules = [(at(y), hw1) for y, hw1 in rules]
    parts, white, black = ([move(p, d=k, y=FOOT*(1-k)) for p in ps] for ps in (parts, white, black))
    if collar:
        c, y = collar[0], at(collar[1]); parts.insert(1, pill(c, y-40, y+40)); rules += [(y+44, collar[2])]*(collar[2] > 0)+[(y-46, collar[3])]*(collar[3] > 0)
    black += [*(rule(*q) for q in rules), *arcos]
    r = blanca([*base(hw)[::-1], *parts, *bead], cuts=white, roce=(18, 18), neto=neto, **kw)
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
             wcuts=fit([union(taper(jaw, 0, .5, W, LW*.9), taper(jaw, .5, 1, LW*.9, LW*.5))]), neto=False)

# --- Las demás piezas ----------------------------------------------------------------------------------------
NOTCH = union(*(union(rect(x-28, 670, x+28, 900), circle(x, 670, 28)) for x in (408, 592)))
SLOT = move(union(rect(-31, 0, 31, 500), circle(0, 0, 31)), a=.906, b=.423, c=-.423, d=.906, x=468, y=520)
MITRE = sym("M499 286L628 286C732 360 754 474 696 578C648 664 560 696 540 772L499 772Z")
CORONET = sym("M499 264.5L660 264.5C684 392 752 516 860 616C806 636 752 612 716 572C692 638 628 652 590 590C568 636 536 652 499 652Z")
CUP = sym("M499 264.5L654 264.5C670 394 716 500 794 580L499 680Z")
def cross(n, a, h, t, c=794):
    """Cruz patada. n: medio grosor en el cruce; a, h: alcance y media altura de los brazos; t: medio ancho arriba."""
    return sym(f"M499 902L{500+t} 902C{500+t-12} 880 {502+n} {c+n+16} {500+n} {c+n}C{518+n} {c+n+2} {500+a-22} {c+h-8} {500+a} {c+h}L{500+a} {c-h}"
               f"C{500+a-22} {c-h+8} {518+n} {c-n-2} {500+n} {c-n}C{502+n} {c-n-16} {500+n+9} 660 {500+n+17} 640L499 640Z")
BEAD = 64                    # bolita del alfil y de la dama

def king(top):
    return C([neck(214, 184, 256), top, soft(CUP, 5)], 330, 178, k=.906, collar=(222, 252, 126, 146),
             white=[line("M222 566C400 543 600 543 778 566", W/.906, True)], black=[line("M258 560C420 541 580 541 742 560", LB/.906, True)])

SET = {
 "pawn": C([neck(184, 98, 410)], 256, 148, k=.962, bead=[circle(500, 554, 142)], collar=(172, 412, 0, 64), arcos=[bajo(554, 142, 64)]),
 "rook": C([neck(222, 178, 540), sym("M499 500L690 500C704 540 722 560 740 590L499 590Z"), soft(minus(rect(236, 556, 764, 786), NOTCH), 6)], 322, 186, k=.936, rules=[(562, 190), (492, 142)]),
 "knight": knight(),
 "queen": C([neck(214, 184, 256), circle(500, 616, 144), soft(CORONET, 6)], 330, 178, k=.888, bead=[circle(500, 726, BEAD)], collar=(222, 252, 130, 146),
            black=[line("M384 618C392 614 400 606 410 592C430 636 464 652 500 652C536 652 570 636 590 592C600 606 608 614 616 618", LB/.94, True)]),
 "king": king(cross(45, 120, 62, 70)),
}
# la cruz maciza se ve más pesada que la hueca: la del rey negro va más fina
_b = king(cross(32, 110, 53, 58))
SET["king"].update(black=_b["black"], open=_b["open"], body=_b["body"], bsil=_b["sil"])

# Perspectiva: semiancho a cada altura y fuerza de la curva (1 en la base y los collarines, 0 en las cabezas).
SET = perspectiva(SET, {
 "pawn": (((50, 252), (140, 180), (412, 172)), ((0, 1), (900, 1)), (554, 142)),
 "rook": (((50, 320), (146, 220), (500, 190), (580, 250)), ((580, 1), (736, .35))),
 "knight": (((50, 320), (146, 215)), ((150, 1), (250, 0))),
 "queen": (((50, 328), (146, 215), (240, 222)), ((280, 1), (400, 0))),
 "king": (((50, 328), (146, 215), (240, 222)), ((280, 1), (400, 0))),
})

# --- Alfil, con sus listones: una onda limpia de corte oblicuo ---
from estilos.listones import alfil, espejo, liston
_l = liston([(478, 120, 1), (566, 55), (690, 45), (790, 71), (884, 37)])
_k = lambda p: move(p, d=.9, y=FOOT*.1+34)
SET["bishop"] = alfil([pill(186, 253, 333), _k(soft(move(minus(MITRE, SLOT), d=.92, y=23), 7)), circle(500, 685, BEAD)], [espejo(_l), _l],
                      (((112, 160), (190, 116), (294, 186)), ((0, 1), (334, 1), (434, 0))), a=112, y=266, rules=[(337, 104), (246, 74)])
