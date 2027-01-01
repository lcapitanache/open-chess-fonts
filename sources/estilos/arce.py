"""Arce: juego de torneo sobrio, de caballo tallado a cuchilla y torre de una sola ranura."""
from geometria import *
from estilos.ebano import LW, LB, blanca, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import final
from estilos.viena import canto
from estilos.perspectiva import perspectiva

T0, W = 188, 29          # W: grosor único de contornos y uniones
def base(hw, a):
    R = 500+hw; x = R-76; A = 500+a; m = (x-A)*.5
    return [sym(f"M499 50L{R-46} 50C{R-2} 78 {R-6} 134 {x} 156C{x-m:.0f} {156+m*.3:.0f} {A+4} {max(168, 156+m*.35):.0f} {A} {T0}L499 {T0}Z"),
            soft(rect(500-hw, 0, 500+hw, 78), 16)]
def peana(hw): return soft(rect(500-hw, 0, 500+hw, 78), 16)
def domo(hw, a): return inter(base(hw, a)[0], rect(0, 72, 1000, 900))
def pie(hw, f, b, y):
    """Domo y cuello de un solo trazo: pasa por el semiancho f a la altura T0 y llega con semiancho b a la altura y."""
    R = 500+hw; x = R-76; F = 500+f; d, e = x-F, f-b
    return sym(f"M499 72L{R-24} 72C{R-2} 92 {R-6} 138 {x} 156C{x-d*.4:.0f} {156+d*.103:.0f} {F+d*.3:.0f} {T0-min(14, d*.14):.0f} {F} {T0}"
               f"C{F-e*.45:.0f} {T0+14*e/d*1.3:.0f} {500+b} {T0+(y-T0)*.45:.0f} {500+b} {y}L499 {y}Z")
def filete(p): return inter(p, stroked(p, 2*W))
def limpia(partes, cortes=()):
    """Blanca sin empalmes: cada parte tapa a las anteriores y lleva su contorno entero por dentro, de un solo grosor."""
    r = blanca(partes, wcuts=cortes); s = r["sil"]; o = filete(partes[0])
    for p in partes[1:]: o = union(minus(o, union(p, stroked(p, 2*W+4))), filete(p))
    r["white"] = union(filete(s), inter(s, union(o, *cortes))); return r
def torneada(parts, hw, st, white=(), black=(), rules=(), collar=None, union_pie=None):
    """Silueta continua, sin escalones: pie, cuello y collar van fundidos, y entre pieza y pieza hay una sola línea."""
    p, rules = pie(hw, *st), list(rules)
    if collar: c, y = collar; p = union(p, canto(c, y-36, y+36)); rules.append((y+33, c*.45))
    if union_pie: p = union(p, union_pie)
    r = limpia([peana(hw), p, *parts], [line(f"M0 {T0}L1000 {T0}", W), *white])
    return final(r, union(*black, *(rule(*z) for z in rules), rule(T0, st[0]-34), rule(75, hw-70)))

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
    r = limpia([peana(312), domo(312, 196), s], lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+4, 180), rule(71, 242)))

# --- Las demás: cabeza grande sobre cuello corto ---
CONO = union(agranda(440, 316, 1.28, 1.09)[0](sym("M499 440L602 440L674 600C676 612 668 618 656 624C626 638 596 648 560 656L499 656Z")), canto(118, 524, 594))
CRUZ = agranda(670, 574, 1.3, 1.58)[0](union(soft(rect(392, 708, 608, 788), 5), oval(500, 786, 72, 48), rect(456, 670, 544, 740)))
crece, linea = agranda(430, 316, 1.25, 1.26)
COPA = soft(crece(sym("M499 430L594 430C594 506 608 552 672 582C682 588 682 600 670 606C648 616 620 610 606 594C598 614 590 622 574 622C556 622 548 612 542 590C532 614 516 622 499 622Z")), 4)
FESTON = linea("M397 598C404 614 412 622 426 622C444 622 452 612 458 590C468 614 484 622 500 622C516 622 532 614 542 590C548 612 556 622 574 622C588 622 596 614 603 598", LB, True)
FRASCO = agranda(408, 316, 1.3, 1.15)[0](sym("M499 408L594 408C626 440 642 476 642 518C642 600 558 640 556 744L499 744Z"))
FALDA = soft(sym("M499 414L566 414C594 396 628 372 650 346C658 332 650 312 634 310L499 310Z"), 4)
FILO = line("M440 389C470 367 530 367 560 389", LB, True)
def rey(c): return torneada([CONO, c], 322, (136, 78, 262), collar=(204, 286), rules=[(486, 158)])
def peon(r): return torneada([circle(500, 372+r, r)], 262, (100, 56, 320), union_pie=FALDA, black=[FILO])
SET = {
 "king": rey(CRUZ),
 "queen": torneada([oval(500, 546, 146, 152), COPA, oval(500, 726, 64, 57)], 322, (134, 76, 262), collar=(200, 286), black=[FESTON]),
 "bishop": torneada([soft(FRASCO, 3), oval(500, 722, 100, 57)], 304, (124, 70, 262), collar=(176, 286),
                    white=[line("M402 612L402 576L420 456", LW+4, True)], black=[line("M406 566L420 456", LB+2, True)], rules=[(650, 48)]),
 "knight": knight(),
 "rook": torneada([sym("M499 446L640 446C664 450 656 494 686 506C694 510 696 516 696 524L696 540L499 540Z"),
                   soft(minus(rect(268, 532, 732, 762), rect(466, 664, 534, 900)), 6)], 322, (170, 112, 458), rules=[(530, 166), (437, 84)]),
 "pawn": peon(160),
}
# lo macizo se ve más grande que lo hueco: la cruz del rey negro y la cabeza de su peón van algo menores
NEGRAS = {"king": rey(move(CRUZ, a=.9, d=.95, x=50, y=574*.05)), "pawn": peon(152)}
for n, p in NEGRAS.items(): SET[n].update({k: p[k] for k in ("black", "open", "body")}, bsil=p["sil"])
PERFIL = {
 "king": (((150, 320), (200, 236), (262, 216), (600, 230)), ((0, 1), (580, 1), (640, 0))),
 "queen": (((150, 320), (200, 232), (262, 212), (560, 230)), ((470, 1), (560, 0))),
 "bishop": (((150, 300), (200, 214), (262, 186), (440, 180)), ((300, 1), (400, 0))),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 224), (450, 160), (530, 226)), ((530, 1), (762, .35))),
 "pawn": (((150, 260), (200, 180), (330, 140)), ((380, 1), (430, 0))),
}
SET = perspectiva(SET, PERFIL)
