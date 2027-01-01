"""Balaustre: piezas de cuerpo en pera sobre basa de cojín, corona estriada, alfil de mitra abierta y caballo de gran crin."""
from geometria import *
from estilos.ebano import LW, LB, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import final
from estilos.viena import canto, clara
from estilos.perspectiva import perspectiva

T0 = 150                     # altura de la basa
def basa(hw):
    """Peana recta y cojín, donde apoya la pieza."""
    c, x = 500+hw-34, 500+hw
    cojin = sym(f"M499 50L{c-20} 50C{c+4} 62 {c+6} 104 {c-28} 118C{c-80} 134 {500+hw*.42:.0f} 140 {500+hw*.26:.0f} {T0+18}L499 {T0+18}Z")
    return [cojin, soft(rect(500-hw, 0, x, 64), 14)]
def pera(a, b, y, c=None, m=92):
    """Cuerpo en pera: panza de semiancho a, cuello b a la altura y; c es el vuelo del borde, si lo lleva."""
    p = T0+m; h = y-p; n = p+h*.62
    o = f"M499 {T0-14}L{500+a*.62:.0f} {T0-14}C{500+a*.9:.0f} {T0+12} {500+a} {T0+44} {500+a} {p}C{500+a} {p+h*.24:.0f} {500+b} {p+h*.34:.0f} {500+b} {n:.0f}"
    return sym(o+(f"C{500+b} {y-62} {500+b+4} {y-58} {500+c-22} {y-56}C{500+c+8} {y-52} {500+c+8} {y-4} {500+c-22} {y}L499 {y}Z" if c else f"L{500+b} {y}L499 {y}Z"))
def pieza(hw, partes, white=(), black=(), rules=(), panza=None):
    """panza: altura y semiancho del filete del cuerpo."""
    cojin, peana = basa(hw)           # el cuerpo va fundido con el cojín, sin línea entre los dos
    r = clara([union(cojin, partes[0]), peana, *partes[1:]], [*white, *([line(f"M{500-panza[1]} {panza[0]}L{500+panza[1]} {panza[0]}", LW-3)] if panza else [])])
    o = [*black, *(rule(*z) for z in rules), rule(60, hw-62)]
    if panza: o.append(rule(panza[0], panza[1]-26))
    return final(r, union(*o))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 2.36, 2.3
def q(x, y, *e): return (500+(x-217)*SX, T0+(582-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CUERPO = [(196,592,1),(184,586),(172,572),(160,555),(148,535),(141,515),(139,498),(142,482),(150,470),(165,457),(185,440),(205,425),(213,418),(216,410),(207,402,1),(190,404),(175,405,1),(170,399),(162,395),(150,395),(140,399),
          (133,411,1),(113,412,1),(111,400,1),(100,398),(91,392,1),(97,384,1),(89,382,1),(87,370),(88,358),(95,350),(115,344),(145,333),(168,325),(183,320,1),(190,311),(200,301),(215,297),(235,296),(252,297,1)]
# Mechones: la muesca del borde y el final de su corte.
CRIN = [((269,301),(271,340)), ((288,307),(281,344)), ((308,321),(285,362)), ((323,343),(278,385)), ((335,368),(272,412)), ((342,396),(268,438)),
        ((344,425),(267,463)), ((342,454),(270,487)), ((336,482),(280,507))]
def crin():
    ps = [(252,297)]+[m for m, _ in CRIN]+[(326,512)]; o = []
    for (x0, y0), (x1, y1) in zip(ps, ps[1:]):
        d = math.hypot(x1-x0, y1-y0); nx, ny = (y1-y0)/d, -(x1-x0)/d
        o += [(x0+(x1-x0)*.5+nx*5, y0+(y1-y0)*.5+ny*5), (x0+(x1-x0)*.86+nx*6, y0+(y1-y0)*.86+ny*6), (x1-nx*3, y1-ny*3, 1)]
    return o
def knight():
    s = P(curva(g(CUERPO+crin()+[(326,526),(315,534),(303,531),(296,530,1),(287,546),(276,563),(264,577),(250,586),(238,592,1)]))+"Z")
    s = inter(union(s, stroked(s, 14)), rect(0, T0-14, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(169, 343)
        return [minus(circle(x, y, 33*f), circle(x, y, 19)), circle(x, y, 8),
                drop(*q(102, 363), 9*f, *q(106, 357)),
                T([(100 if neg else 95,386),(108,384),(120,380)], .9, .9, .4),                               # boca
                T([(222 if neg else 213,406),(232,408),(250,402),(260,388),(263,366)], 1, 1, .9, .4),         # quijada
                T([(220,354),(229,342),(234,327),(242,319),(248,329),(247,346),(240,361)], .5, .9, .9, .9, .5),   # oreja
                T([(187,337),(195,349),(206,359)], .9, .8, .4),                                              # ceja
                T([(196 if neg else 184,318),(208,314),(226,313),(242,309)], .9, .9, .4),                     # copete
                T([(256,306) if neg else (252,299),(256,322),(264,348),(270,370),(264,400),(257,435),(256,465),(260,490),(271,511),(286,523) if neg else (295,530)], 1, 1, 1, 1, 1),
                *(T([(m[0]-(m[0]-c[0])*.13, m[1]+(c[1]-m[1])*.13) if neg else m, ((m[0]+c[0])/2+2, (m[1]+c[1])/2+2), c], .9, .8, .35) for m, c in CRIN)]
    r = clara([*basa(312), s], lines(LW))
    # Con las puntas de los mechones a .1 en vez de .13, skia no puede recortar el brillo de la negra.
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+20, 78), rule(60, 250)))

# --- Las demás ---
CUPULA = oval(500, 752, 88, 80)
CORONA = soft(sym("M499 496L606 496C622 590 660 648 690 706C698 732 688 752 660 756L499 760Z"), 5)      # del rey, estriada
ESTRIAS = [(588, 126), (642, 152), (696, 180)]
CUENCO = soft(sym("M499 484L570 484C650 516 690 570 694 640C696 690 694 726 684 772L612 690L499 690Z"), 3)
PETALO = soft(sym("M499 590L504 590C552 640 590 690 592 742C574 784 540 806 499 806Z"), 3)               # el de delante, con la cúpula
MITRA = union(soft(minus(sym("M499 436L556 436C626 462 656 520 656 580C656 660 620 700 612 770L499 770Z"),
                         sym("M499 590L504 590C532 594 538 626 542 660L554 790L554 900L499 900Z")), 3), circle(586, 778, 37), circle(414, 778, 37))
def peon(k):
    """k: semiancho de la seta; la de la negra va algo menor, porque lo macizo se ve más grande."""
    return pieza(264, [sym(f"M499 {T0-14}L572 {T0-14}C608 {T0+12} 626 {T0+44} 626 242C626 312 568 326 568 384C568 440 586 464 {500+k*.84:.0f} 480C{500+k} 490 {500+k+6} 512 {500+k-3} 540C{500+k*.87:.0f} 640 {500+k*.45:.0f} {536+k} 500 {536+k}L499 {536+k}Z")], panza=(236, 126))
TORRE = sym("M499 0L744 0C754 0 760 8 758 20L640 500L499 500Z")
COPA = soft(minus(sym("M499 496L636 496L704 588L704 752L499 752Z"), rect(474, 664, 526, 900)), 5)
HILADAS = [(y, 258-y*.245) for y in (110, 208, 306, 404)]
def torre():
    r = clara([TORRE, COPA], [line(f"M0 {y}L1000 {y}", LW-3) for y in (*(h[0] for h in HILADAS), 644)])
    return final(r, union(*(rule(y, h-32) for y, h in HILADAS), rule(499, 112), rule(644, 176)))
def estria(y, h): return line(f"M{500-h} {y}L{500+h} {y}", LW-3)
SET = {
 "king": pieza(322, [union(pera(140, 70, 440), canto(142, 428, 500)), CUPULA, CORONA], white=[estria(y, h+20) for y, h in ESTRIAS],
               rules=[*((y, h-30) for y, h in ESTRIAS), (756, 62), (498, 82)], panza=(236, 140)),
 "queen": pieza(322, [pera(136, 66, 486, 122), CUENCO, PETALO], white=[minus(estria(y, h+20), PETALO) for y, h in ((558, 170), (624, 190))],
                black=[minus(rule(y, h), union(PETALO, stroked(PETALO, 40))) for y, h in ((558, 128), (624, 156))]+[inter(stroked(PETALO, LB*2), inter(PETALO, rect(0, 0, 1000, 668)))],
                rules=[(486, 60)], panza=(236, 136)),
 "bishop": pieza(304, [pera(130, 62, 440, 112), MITRA], rules=[(438, 50)], panza=(236, 130)),
 "knight": knight(),
 "rook": torre(),
 "pawn": peon(178),
}
_b = peon(168); SET["pawn"].update({k: _b[k] for k in ("black", "open", "body")}, bsil=_b["sil"])
PERFIL = {
 "king": (((60, 322), (150, 150), (430, 110), (600, 150), (750, 186)), ((0, 1), (760, .8), (815, 0))),
 "queen": (((60, 322), (150, 150), (490, 116), (620, 180)), ((0, 1), (640, .8), (700, 0))),
 "bishop": (((60, 304), (150, 140), (440, 100)), ((440, 1), (520, 0))),
 "knight": (((60, 310), (150, 150)), ((160, 1), (240, 0))),
 "rook": (((20, 258), (500, 140), (590, 204)), ((590, 1), (752, .5))),
 "pawn": (((60, 264), (150, 130), (440, 110)), ((380, 1), (450, 0))),
}
SET = perspectiva(SET, PERFIL)
