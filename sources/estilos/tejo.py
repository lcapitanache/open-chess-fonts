"""Tejo: juego de café francés. Caballo de talla angulosa, con la crin en escalera, y alfil de corte a la izquierda."""
from geometria import *
from estilos.ebano import LW, LB, W, bajo, blanca, pill, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import canto, final, pie
from estilos.arce import T0, domo, peana
from estilos.perspectiva import perspectiva

def disco(hw, y0, y1, c=.45):
    """Collarín de canto afilado: plano en el centro y en cuña hacia los lados."""
    m, h = (y0+y1)/2, hw*c; return soft(sym(f"M499 {y0}L{500+h:.0f} {y0}C{500+hw*.8:.0f} {y0} {500+hw} {m-12} {500+hw} {m}C{500+hw} {m+12} {500+hw*.8:.0f} {y1} {500+h:.0f} {y1}L499 {y1}Z"), 3)
def torneada(parts, hw, st, white=(), black=(), rules=(), collar=None, neto=True):
    cuerpo, rules = [pie(hw, st[0]+48, *st)], list(rules)
    if collar:
        c, y, c2 = collar; cuerpo += [disco(c, y-34, y+51, .7), pill(c2, y+22, y+99)]; rules += [(y-43, st[0]-22), (y+40, c2-32), (y+83, c2-40)]
    return final(blanca([peana(hw), *cuerpo, *parts], [line(f"M0 {T0}L1000 {T0}", W)], cuts=white, roce=(W+2, 18), neto=neto), union(*black, *(rule(*z) for z in rules), rule(T0, st[0]+14), rule(75, hw-70)))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 2.85, 2.18
def q(x, y, *e): return (500+(x-160)*SX, T0+8+(632-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
PELDANOS = [462+21.5*i for i in range(7)]           # alturas de los cortes de la crin
def borde(y): return 259-(y-400)*.018               # perfil de la nuca
CUERPO = [(86,640,1),(79,629,1),(73,610),(67,585),(60,563,1),(67,555),(78,549),(87,541),(96,529),(110,515),(128,501),(142,487,1),(136,479),(123,472),(108,470),(92,473),(78,478),(67,475),(60,463),(65,455,1),
          (59,447),(62,438),(74,429,1),(65,420),(59,412),(61,402),(70,396),(82,389),(95,388),(112,391),(130,390),(145,387),(157,383),(165,374),(176,357,1),(214,357,1),(224,372),(234,381),(259,384,1), (259,420), (258,452,1)]
for _y in PELDANOS: CUERPO += [(borde(_y)-5, _y, 1)] + [(borde(_y+10), _y+5), (borde(_y+12), _y+15)]*(_y < 590)
CUERPO += [(256,600),(257,624,1),(236,640,1)]
def knight():
    s = P(curva(g(CUERPO))+"Z"); s = inter(union(s, stroked(s, 10)), rect(0, T0-8, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(158, 408); e = 13 if neg else 0
        o = [minus(circle(x, y, 34*f), circle(x, y, 20)), circle(x, y, 8.5),
             move(drop(*q(77, 407), 10*f, *q(82, 402)), x=0 if neg else 24, y=0 if neg else -18),       # más adentro en la blanca: no toca el contorno
             T([(72 if neg else 63,454),(85,451),(100,453),(112,458)], 1, 1, .5),                   # boca
             T([(150 if neg else 141,488),(167,490),(190,483),(221,466)], 1, 1, .9, .5),            # quijada
             T([(118,431),(130,428),(144,433)], .4, .9, .4),                                        # pómulo
             T([(206,416),(220,409),(234,404)], .4, 1, .5),                                         # oreja
             T([(214,434),(232,431),(258-e,431)], .5, 1.2, 1.2),
             T([(180-(0 if neg else 8),378),(220+(0 if neg else 12),378)], .9, .9),                    # copete
             T([(124,520),(119,550),(120,585),(130,614)], .4, 1, 1, .4),                              # pecho
             T([(181,520),(175,550),(176,585),(183,612)], .4, 1, 1, .4)]
        for i, v in enumerate(PELDANOS):
            d = max(0, v-540)*.22; o.append(T([(231-d,v),(borde(v)-e,v)], .9, .9))
        return o
    r = blanca([peana(312), domo(312, 196), s], wcuts=lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+4, 180), rule(71, 242)))

# --- Las demás ---
_c = lambda y, kx, ky: agranda(y, 352, kx, ky)          # cabezas ampliadas a la medida de Ébano, sobre collares más bajos
COPA = _c(430, 1.68, 1.15)[0](sym("M499 430L586 430L664 584C668 594 664 600 656 604L592 640L499 640Z"))
CRUZ = soft(agranda(640, 608, 1.18, 1.14)[0](sym("M499 640L580 640L546 706L596 706L596 786L545 786L566 826C546 832 522 835 499 835Z")), 3)
CORONA = soft(_c(430, 1.72, 1.16)[0](sym("M499 430L586 430C586 540 606 626 672 668C686 680 686 694 672 706L640 730L499 730Z")), 4)
ONDA = [(342,690),(368,672),(394,666),(420,682),(446,690),(472,672),(500,664),(528,672),(554,690),(580,682),(606,666),(632,672),(658,690)]
PERA = minus(soft(agranda(404, 314, 1.38, 1.18)[0](sym("M499 404L586 404C630 428 656 464 656 510C656 590 600 646 568 726L499 726Z")), 4), P("M430 480L468 493L396 720L340 700Z"))
CABEZA = soft(minus(rect(250, 552, 750, 756), rect(460, 672, 540, 900)), 5)
SET = {
 "king": torneada([union(COPA, canto(146, 556, 632)), CRUZ], 322, (116, 272), collar=(214, 284, 186), rules=[(540, 190)]),
 "queen": torneada([CORONA, circle(500, 744, 62)], 322, (116, 272), collar=(210, 284, 182),
                   white=[_c(430, 1.72, 1.16)[1](curva([(x, y-14) for x, y in ONDA]), LW, True)], black=[_c(430, 1.72, 1.16)[1](curva([(x, y-14) for x, y in ONDA if 360 < x < 640]), LB, True)]),
 "knight": knight(),
 "rook": torneada([soft(sym("M499 474L690 474L712 580L499 580Z"), 4), CABEZA], 316, (146, 500), rules=[(551, 184), (463, 108)]),
 "pawn": torneada([disco(138, 362, 446, .3), circle(500, 548, 134)], 262, (76, 382), black=[bajo(548, 134, 66)], rules=[(354, 46)]),
}
PERFIL = {
 "king": (((150, 320), (200, 236), (292, 214), (372, 176), (560, 280)), ((0, 1), (570, 1), (650, 0))),
 "queen": (((150, 320), (200, 232), (292, 210), (372, 172), (640, 310)), ((0, 1), (660, 1), (730, .3))),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 218), (470, 160), (550, 250)), ((550, 1), (756, .4))),
 "pawn": (((150, 260), (200, 180), (360, 138)), ((0, 1), (900, 1)), (548, 134)),
}
SET = perspectiva(SET, PERFIL)

# --- Alfil, con sus listones ---
from estilos.listones import alfil, espejo, liston
# Listones de quiebros rectos, cruzados y de punta en cuña.
_l = liston([(474, 132, 1), (600, 46, 1), (760, 84, 1), (892, 44, 1)], P("M900 -60L960 -60L960 150L820 150Z"))
SET["bishop"] = alfil([disco(176, 212, 296, .7), pill(150, 266, 342), PERA, oval(500, 720, 108, 54)], [espejo(_l), _l],
                      (((112, 160), (190, 108), (260, 176), (320, 140)), ((0, 1), (345, 1), (440, 0))), a=100, y=230, rules=[(203, 72), (288, 112), (344, 92)], nudo=False)
