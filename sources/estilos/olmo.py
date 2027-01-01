"""Olmo: juego de torneo clásico, con el caballo de crin dentada, la cruz patada y el alfil de corte abierto."""
from geometria import *
from estilos.ebano import LW, LB, blanca, cross, pill, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import final
from estilos.arce import T0, base, torneada
from estilos.perspectiva import perspectiva

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo); en la foto mira a la derecha ---
SX, SY = 2.2, 1.72
def q(x, y, *e): return (500-(x-1803)*SX, T0+8+(777-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
NUCA = [(1704,474),(1697,492),(1692,512),(1690,535),(1689,560),(1690,590),(1693,612),(1699,632),(1704,655),(1709,680),(1710,705),(1706,725),(1697,745)]
CABEZA = [(1684,433,1),(1698,426),(1716,427),(1730,434),(1743,440),(1770,437),(1800,439),(1850,449),(1880,458),(1906,461),(1918,467),(1922,481),(1930,497),(1936,518,1),(1926,524,1),(1905,518),(1886,517,1),
          (1884,527,1),(1905,536),(1926,542,1),(1920,553),(1922,563,1),(1909,566),(1898,575,1),(1888,566),(1876,555),(1860,550),(1838,552),(1815,561),(1799,568,1),(1803,580),(1812,589,1),(1830,603),(1860,625),
          (1888,645),(1905,664),(1914,684),(1915,696),(1914,709),(1919,722),(1924,736),(1921,752),(1912,768),(1902,779,1)]
def crin(n=8):
    """Dientes de la crin, de abajo arriba: punta hacia fuera, borde de arriba casi recto."""
    ps = puntos(NUCA, 20); X = lambda y: min(ps, key=lambda p: abs(p[1]-y))[0]; o = [(1694,778,1),(1680,768),(1672,750,1)]
    a, b = 752, 476; h = (a-b)/n
    for i in range(n):
        y = a-h*i; x = X(y-4)
        o += [(x+1, y-3, 1)]
        if i < n-1: u = X(y-h+5); o += [(X(y-h*.45)-15, y-h*.42), (u-25, y-h+2, 1)]
    return o + [(1696,464),(1689,450)]
def knight():
    s = P(curva(g(CABEZA+crin()))+"Z"); s = inter(union(s, stroked(s, 14)), rect(0, T0-8, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(1799, 470)
        return [minus(circle(x, y, 33*f), circle(x, y, 19)), circle(x, y, 8),
                drop(*q(1910, 480), 10*f, *q(1900, 490)),
                T([(1735,486),(1739,508),(1750,532),(1768,553),(1795,564)], .5, 1, 1, 1),          # quijada
                T([(1822,503),(1845,497),(1868,505)], .4, .9, .4),                                  # pómulo
                T([(1709,450),(1716,458),(1728,464)], .9, .8, .4) if neg else T([(1706,447),(1714,457),(1727,464)], 1, .9, .4),                                   # oreja
                T([(1719,520),(1715,560),(1719,610),(1732,655),(1747,695),(1746,738)], .4, .9, 1, 1, .4),   # cuello
                T([(1790,604),(1822,640),(1846,682),(1852,726)], .4, .9, 1, .4)]
    r = blanca([*base(312, 200), s], wcuts=lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+4, 190), rule(71, 242)))

# --- Las demás ---
CONO = sym("M499 430L590 430L672 598C676 612 668 620 654 624C610 640 560 648 499 648Z")
CORONA = sym("M499 430L590 430C598 496 626 552 680 612C690 626 684 646 666 648C646 646 630 630 618 604C608 610 600 622 594 640C572 634 556 616 546 596C530 604 510 618 500 636L499 636Z")
ONDA = "M402 618C424 616 440 600 454 582C474 588 490 602 500 618C510 602 526 588 546 582C560 600 576 616 598 618"
MITRA = minus(soft(sym("M499 404L588 404C596 452 644 498 644 560C644 626 574 664 534 716L499 716Z"), 4), P("M562 740L526 740L478 530L508 523Z"))
ALMENAS = union(rect(390, 690, 430, 900), rect(570, 690, 610, 900))
FALDA = sym("M499 440L556 440L634 396C640 386 634 374 622 370L596 352L499 352Z")
def rey(c): return torneada([c, CONO], 322, 222, (104, 350), collar=(182, 376, 140), rules=[(604, 120)])
SET = {
 "king": rey(move(cross(46, 124, 64, 74), y=-68)),
 "queen": torneada([circle(500, 756, 46), oval(500, 640, 92, 84), soft(CORONA, 3)], 322, 220, (102, 346), collar=(178, 370, 138), black=[line(ONDA, LB, True)]),
 "bishop": torneada([MITRA, circle(500, 744, 46)], 304, 188, (86, 318), collar=(156, 342, 120)),
 "knight": knight(),
 "rook": torneada([sym("M499 500L640 500L652 540L668 548L668 584L499 584Z"), soft(minus(rect(318, 576, 682, 750), ALMENAS), 6)], 316, 214, (136, 512), rules=[(574, 150), (491, 100)]),
 "pawn": torneada([circle(500, 560, 130), soft(FALDA, 4)], 262, 170, (72, 364), rules=[(446, 40), (342, 44)]),
}
# la cruz maciza se ve más pesada que la hueca: la del rey negro va más fina
b = rey(move(cross(34, 114, 55, 62), y=-68)); SET["king"].update({k: b[k] for k in ("black", "open", "body")}, bsil=b["sil"])
PERFIL = {
 "king": (((150, 320), (200, 236), (376, 182), (440, 140), (610, 174)), ((0, 1), (600, 1), (640, 0))),
 "queen": (((150, 320), (200, 232), (370, 178), (436, 138), (600, 176)), ((560, 1), (620, 0))),
 "bishop": (((150, 300), (200, 200), (342, 156), (400, 120)), ((430, 1), (520, 0))),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 220), (480, 146), (570, 176)), ((570, 1), (750, .4))),
 "pawn": (((150, 260), (200, 180), (360, 126)), ((420, 1), (470, 0))),
}
SET = perspectiva(SET, PERFIL)
