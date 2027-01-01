"""Sillar: juego de bases en tambor y toros anchos, con torre de sillares, rey de copa plana y caballo de hocico largo."""
from geometria import *
from estilos.ebano import blanca, LB, LW, rule, bajo, soft, W
from estilos.boj import trazo
from estilos.adria import canto, final
from estilos.perspectiva import perspectiva

T0 = 166                     # altura de la base: tambor y toro
def base(hw): return [soft(rect(500-hw, 0, 500+hw, 104), 14), canto(hw-22, 75, T0)]
def fuste(a, b, y): return sym(f"M499 {T0-W}L{500+a} {T0-W}C{500+b+(a-b)*.35:.0f} {T0+(y-T0)*.16:.0f} {500+b} {T0+(y-T0)*.55:.0f} {500+b} {y}L499 {y}Z")
def pieza(partes, hw, st, white=(), black=(), rules=()):
    """st: semianchos del fuste y su altura."""
    r = blanca([*base(hw), fuste(*st), *partes], white, roce=(18, 18), neto=True, suelo=0)
    return final(r, union(*black, *(rule(*z) for z in rules), rule(T0-14, st[0]-44), rule(90, hw-72)))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 1.8, 1.82            # el caballo no pasa de la altura del alfil
def q(x, y, *e): return (500+(x-178)*SX, T0-6+(655-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CONTORNO = [(46,672,1), (68,638), (104,600), (146,561), (165,540), (163,526), (150,518), (134,518), (115,526), (98,538), (80,539), (62,529), (43,511,1), (58,498,1), (53,490), (30,486,1),
            (28,470), (31,455), (39,441), (54,429), (78,418), (106,405), (134,392), (156,378), (180,368), (198,352), (210,342,1), (212,330), (222,321,1), (236,329), (246,337), (266,338), (285,352), (303,376), (318,406), (326,436), (328,466),
            (326,500), (319,540), (311,575), (309,605), (309,632), (310,672,1)]
def knight():
    s = P(curva(g(CONTORNO))+"Z"); s = union(s, stroked(s, 10)); s = inter(s, rect(0, T0-W, 1000, 905))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(157, 417)
        return [minus(circle(x, y, 28*f), circle(x, y, 14)), circle(x, y, 6.5),                                   # ojo
                drop(*q(57, 459), 8*f, *q(63, 448)),
                T([(61 if neg else 55,496),(88,490),(120,478)], 1, 1, .4),                                      # boca
                *([T([(219,340),(224,349),(222,362)], .8, 1, .4)] if neg else []),                              # oreja
                T([(206,436),(212,466),(203,494),(184,513)], .4, 1, 1, .4),                                     # carrillo
                T([(263,365),(261,402),(250,450),(239,500),(231,556)], .5, 1, 1, 1, .4),                        # crin
                T([(293,409),(293,442),(286,490),(276,540),(270,572)], .4, 1, 1, 1, .4)]
    r = blanca([*base(300), s], lines(LW), roce=(18, 18), neto=True, suelo=0)
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0-14, 212), rule(90, 228)))

# --- Las demás ---
CUELLO = [canto(206, 292, 372), canto(154, 343, 418)]
JUNTAS = [(296, 46), (358, 110), (404, 76)]
COPA = soft(sym("M499 389L606 389C612 520 664 640 784 734L784 786L499 786Z"), 5)
TAPA = canto(150, 757, 846)
CALIZ = soft(sym("M499 389L606 389C614 480 636 556 676 630L676 690L499 690Z"), 5)
def petalo(x, a): return rect(x-a, 630, x+a, 752, 30)
CORONA = soft(union(rect(194, 652, 806, 730, 20), *(petalo(x, a) for x, a in ((500, 92), (343, 55), (657, 55), (231, 47), (769, 47)))), 9)
ALMENAS = union(rect(372, 690, 424, 900), rect(576, 690, 628, 900))
CABEZA = soft(minus(rect(252, 471, 748, 776), ALMENAS), 6)
ANILLO = inter(minus(inset(canto(216, 420, 500), 4), rect(314, 448, 686, 472, 11)), rect(0, 0, 1000, 474))      # redondea los extremos de la franja bajo la cabeza
def hiladas(w): return [line(d, w) for d in ("M300 250L700 250", "M300 338L700 338", "M500 150L500 250", "M434 250L434 338", "M566 250L566 338", "M500 338L500 426")]
SET = {
 "king": pieza([CUELLO[0], CUELLO[1], COPA, TAPA], 322, (170, 76, 320), rules=[*JUNTAS, (772, 112)]),
 "queen": pieza([CUELLO[0], CUELLO[1], CALIZ, CORONA, circle(500, 801, 78)], 322, (170, 76, 320), rules=[*JUNTAS, (645, 150)], black=[bajo(801, 78, 40)]),
 "knight": knight(),
 "rook": pieza([canto(216, 420, 500), CABEZA], 318, (182, 140, 440), white=[*hiladas(LW), ANILLO], black=[inter(union(*hiladas(LB)), rect(376, 140, 624, 430))], rules=[(424, 104), (486, 150)]),
 "pawn": pieza([canto(150, 362, 444), circle(500, 551, 136)], 262, (140, 54, 382), black=[bajo(551, 136, 62)], rules=[(366, 36)]),
}
PERFIL = {
 "king": (((90, 322), (150, 290), (296, 206), (358, 154), (404, 130)), ((0, 1), (420, 1), (560, 0))),
 "queen": (((90, 322), (150, 290), (296, 206), (358, 154), (404, 130)), ((0, 1), (420, 1), (560, 0))),
 "knight": (((90, 300), (150, 278)), ((T0, 1), (280, 0))),
 "rook": (((90, 318), (150, 290), (460, 216), (560, 248)), ((560, 1), (776, .35))),
 "pawn": (((90, 262), (150, 236), (380, 150)), ((0, 1), (900, 1)), (551, 136)),
}
SET = perspectiva(SET, PERFIL)

# --- Alfil, con sus listones ---
from estilos.listones import alfil, espejo, liston
# Listones en escalón, a escuadra, como hiladas de piedra.
_l = liston([(478, 120, 1), (560, 52, 1), (704, 52, 1), (760, 104, 1), (890, 104, 1)])
PLATO = soft(sym("M499 311L588 311C606 356 660 392 716 436C668 500 588 540 543 690L499 690Z"), 4)
TAJO = P("M541 720L770 720L664 574L572 448L542 464Z")
SET["bishop"] = alfil([canto(186, 208, 290), canto(146, 261, 340), soft(minus(PLATO, TAJO), 6), circle(500, 726, 58)], [espejo(_l), _l],
                      (((112, 160), (190, 108), (258, 186), (325, 120)), ((0, 1), (345, 1), (440, 0))), a=100, y=226, rules=[(199, 72), (275, 104), (326, 90)])
