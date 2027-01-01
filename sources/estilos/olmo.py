"""Olmo: juego de torneo clásico, con el caballo de crin dentada, la cruz patada y el alfil de corte abierto."""
from geometria import *
from estilos.ebano import LW, LB, blanca, cross, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import final
from estilos.arce import T0, FILO, domo, peana, torneada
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
                move(drop(*q(1910, 480), 10*f, *q(1900, 490)), x=0 if neg else 22, y=0 if neg else -4),     # más adentro en la blanca: no toca el contorno
                T([(1735,486),(1739,508),(1750,532),(1768,553),(1795,564)], .5, 1, 1, 1),          # quijada
                T([(1822,503),(1845,497),(1868,505)], .4, .9, .4),                                  # pómulo
                T([(1709,450),(1716,458),(1728,464)], .9, .8, .4) if neg else T([(1706,447),(1714,457),(1727,464)], 1, .9, .4),                                   # oreja
                T([(1719,520),(1715,560),(1719,610),(1732,655),(1747,695),(1746,738)], .4, .9, 1, 1, .4),   # cuello
                T([(1790,604),(1822,640),(1846,682),(1852,726)], .4, .9, 1, .4)]
    r = blanca([peana(312), domo(312, 200), s], lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+4, 180), rule(71, 242)))

# --- Las demás: cabeza grande sobre cuello corto ---
CONO = agranda(430, 316, 1.28, 1.09)[0](sym("M499 430L590 430L672 598C676 612 668 620 654 624C610 640 560 648 499 648Z"))
crece, linea = agranda(430, 316, 1.25, 1.22)
CORONA = sym("M499 316L612 316C622 398 660 462 726 512C756 536 742 592 700 588C674 585 656 570 642 546C634 556 626 564 617 572C590 564 570 544 557 518C537 528 513 545 500 567L499 567Z")
ONDA = linea("M408 617C426 616 440 600 454 582C474 588 490 602 500 618C510 602 526 588 546 582C560 600 574 616 592 617", LB, True)
MITRA = agranda(404, 316, 1.3, 1.165)[0](minus(soft(sym("M499 404L588 404C596 452 644 498 644 560C644 626 574 664 520 722L499 722Z"), 4), P("M562 740L526 740L478 530L508 523Z")))
ALMENAS = union(rect(372, 676, 420, 900), rect(580, 676, 628, 900))
FALDA = soft(sym("M499 414L566 414C590 394 622 382 650 374C668 368 668 344 650 336C630 328 616 320 606 308L499 308Z"), 4)
def rey(c): return torneada([c, CONO], 322, (136, 78, 262), collar=(204, 286), rules=[(501, 156)])
def cruz(*c): return move(cross(*c), d=1.1, y=834-902*1.1)
def peon(r): return torneada([circle(500, 372+r, r)], 262, (100, 56, 322), union_pie=FALDA, black=[FILO])
SET = {
 "king": rey(cruz(48, 130, 66, 70)),
 "queen": torneada([oval(500, 570, 116, 120), soft(CORONA, 3), circle(500, 720, 59)], 322, (134, 76, 262), collar=(200, 286), black=[ONDA]),
 "bishop": torneada([MITRA, circle(500, 722, 61)], 304, (124, 70, 262), collar=(176, 286)),
 "knight": knight(),
 "rook": torneada([sym("M499 446L650 446L670 490L696 502L696 540L499 540Z"), soft(minus(rect(266, 532, 734, 762), ALMENAS), 6)], 322, (172, 116, 458), rules=[(530, 166), (437, 88)]),
 "pawn": peon(160),
}
# la cruz maciza se ve más pesada que la hueca: la del rey negro va más fina
b = peon(152); SET["pawn"].update({k: b[k] for k in ("black", "open", "body")}, bsil=b["sil"])
b = rey(cruz(36, 120, 57, 58)); SET["king"].update({k: b[k] for k in ("black", "open", "body")}, bsil=b["sil"])
PERFIL = {
 "king": (((150, 320), (200, 236), (262, 216), (600, 230)), ((0, 1), (580, 1), (640, 0))),
 "queen": (((150, 320), (200, 232), (262, 212), (560, 230)), ((440, 1), (540, 0))),
 "bishop": (((150, 300), (200, 214), (262, 186), (440, 180)), ((300, 1), (400, 0))),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 224), (450, 160), (530, 226)), ((530, 1), (762, .35))),
 "pawn": (((150, 260), (200, 180), (330, 140)), ((0, 1), (900, 1)), (532, 160)),
}
SET = perspectiva(SET, PERFIL)
