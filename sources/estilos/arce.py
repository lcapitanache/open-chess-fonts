"""Arce: juego de torneo sobrio, de caballo tallado a cuchilla y torre de una sola ranura."""
from geometria import *
from estilos.ebano import LW, LB, blanca, pill, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import fuste, final
from estilos.perspectiva import perspectiva

T0 = 188
def base(hw, a):
    R = 500+hw; x = R-76; A = 500+a; m = (x-A)*.5
    return [sym(f"M499 50L{R-46} 50C{R-2} 78 {R-6} 134 {x} 156C{x-m:.0f} {156+m*.3:.0f} {A+4} {max(168, 156+m*.35):.0f} {A} {T0}L499 {T0}Z"),
            soft(rect(500-hw, 0, 500+hw, 78), 16)]
def torneada(parts, hw, a, st, white=(), black=(), rules=(), collar=None, solid=(), anchos=LW):
    parts, rules = [fuste(a, *st), *parts], list(rules)
    if collar:
        c, y, c2 = collar; parts += [pill(c, y-36, y+36), pill(c2, y+22, y+86)]; rules += [(y-45, st[0]-22), (y+40, c2-32)]
    r = blanca([*base(hw, a-24), *parts], cuts=white, solid=solid)
    return final(r, union(*black, *(rule(*z) for z in rules), rule(T0-10, a-58), rule(71, hw-70)))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 2.5, 2.0
def q(x, y, *e): return (500+(x-226)*SX, T0+12+(693-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CUERPO = [(152,702,1),(126,694,1),(123,686,1),(150,651),(185,606),(201,581),(207,566),(208,555,1),(192,553),(178,550),(160,547,1),(166,554,1),(154,557),(140,556,1),(133,548),(123,530,1),
          (124,512),(128,494,1),(148,485),(165,473),(178,455),(184,441),(189,431,1),(214,431),(222,427,1),(224,394,1),(233,396),(244,407,1),(250,398),(260,399),(276,414),(292,432),(304,449),(316,475),
          (325,510),(330,550),(330,586),(327,630),(322,670),(315,693,1),(300,702,1)]
BANDA = [(243,406),(258,427),(275,449),(291,472),(300,503),(304,540),(304,600),(299,656)]
CORTES = [((268,452),(247,486),(222,518)),((281,466),(262,500),(236,536)),((292,488),(276,520),(252,552)),
          ((278,562),(265,604),(246,642)),((292,580),(282,620),(266,656))]
def knight():
    # Los cortes van solo en la blanca: la negra los rehace más finos, y skia falla al restar tantos a la vez.
    s = P(curva(g(CUERPO))+"Z"); s = inter(union(s, stroked(s, 18)), rect(0, T0-8, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(208, 458)
        o = [minus(circle(x, y, 39*f), circle(x, y, 24)), circle(x, y, 10.5),
             T(((186,449) if neg else (184,441),(186,476),(178,503),(163,517),(143,522)), .9, 1, .5),     # arista del hocico
             T([(249,414),*BANDA[1:]] if neg else BANDA, 1, 1, 1, .5),
             T(((262,433),(282,429)) if neg else ((262,433),(292,428)), .9, .8)]
        return o + [T(c, 1, .9, .4) for c in CORTES]
    r = blanca([*base(312, 196), s], wcuts=lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+4, 180), rule(71, 242)))

# --- Las demás ---
CONO = sym("M499 440L602 440L674 600C676 612 668 618 656 624C626 638 596 648 560 656L499 656Z")
CRUZ = union(soft(rect(392, 708, 608, 788), 5), oval(500, 786, 72, 48), rect(456, 670, 544, 740))
COPA = sym("M499 430L594 430C594 506 608 552 672 582C682 588 682 600 670 606C648 616 620 610 606 594C598 614 590 622 574 622C556 622 548 612 542 590C532 614 516 622 499 622Z")
FESTON = "M397 598C404 614 412 622 426 622C444 622 452 612 458 590C468 614 484 622 500 622C516 622 532 614 542 590C548 612 556 622 574 622C588 622 596 614 603 598"
FRASCO = sym("M499 408L594 408C626 440 642 476 642 518C642 600 558 640 556 744L499 744Z")
FALDA = sym("M499 446L560 446L626 372C632 356 626 350 612 348L499 348Z")
SET = {
 "king": torneada([CONO, CRUZ], 322, 222, (104, 350), collar=(178, 376, 138), solid=[pill(78, 644, 684)], rules=[(604, 122)]),
 "queen": torneada([oval(500, 756, 52, 45), circle(500, 612, 116), soft(COPA, 4)], 322, 220, (102, 346), collar=(176, 370, 136), black=[line(FESTON, LB, True)]),
 "bishop": torneada([soft(FRASCO, 3), oval(500, 748, 82, 43)], 304, 188, (86, 318), collar=(156, 342, 120),
                    white=[line("M424 668L424 640L438 540", LW+4, True)], black=[line("M428 628L438 540", LB+2, True)], rules=[(706, 34)]),
 "knight": knight(),
 "rook": torneada([sym("M499 500L632 500L632 522C640 542 664 548 664 566L664 584L499 584Z"),
                   soft(minus(rect(336, 576, 664, 750), rect(470, 672, 530, 900)), 6)], 316, 208, (122, 512), rules=[(574, 142), (491, 92)]),
 "pawn": torneada([circle(500, 560, 130), soft(FALDA, 4)], 262, 170, (72, 360), rules=[(447, 42), (338, 44)]),
}
PERFIL = {
 "king": (((150, 320), (200, 236), (376, 178), (440, 138), (610, 174)), ((0, 1), (600, 1), (640, 0))),
 "queen": (((150, 320), (200, 232), (370, 176), (436, 136), (600, 176)), ((620, 1), (680, 0))),
 "bishop": (((150, 300), (200, 200), (342, 156), (400, 120)), ((430, 1), (520, 0))),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 218), (480, 134), (570, 164)), ((570, 1), (750, .4))),
 "pawn": (((150, 260), (200, 180), (360, 126)), ((420, 1), (470, 0))),
}
SET = perspectiva(SET, PERFIL)
