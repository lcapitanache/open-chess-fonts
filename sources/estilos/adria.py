"""Adria: juego torneado de tipo Dubrovnik. Los discos se ven ligeramente desde arriba y la bolita del rey y la del alfil son del color contrario."""
import math
from geometria import *
from estilos.ebano import LW, LB, W, bajo, blanca, pill, rule, soft
from estilos.boj import trazo, oval
from estilos.perspectiva import perspectiva

T0 = 188                     # altura de la base abombada

# Perspectiva. Por pieza: semiancho a cada altura y fuerza de la curva. Las cabezas redondas no se curvan.
PERFIL = {
 "king": (((150, 320), (200, 240), (292, 214), (372, 176)), ((392, 1), (480, 0))),
 "queen": (((150, 320), (200, 236), (292, 210), (372, 172), (480, 190), (590, 300)), ((0, 1),)),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 220), (470, 170), (545, 262)), ((545, 1), (754, .35))),
 "pawn": (((150, 260), (200, 180), (380, 150)), ((0, 1), (900, 1)), (545, 132)),
}

# --- Torneado ------------------------------------------------------------------------------------------------
def base(hw, l, r):
    """Peana y base abombada de semiancho hw; el hombro termina en l y r, a la altura T0."""
    def half(a):
        R = 500+hw; x = R-86; A = 500+a; m = (x-A)*.5
        return P(f"M499 56L{R-52} 56C{R-4} 76 {R-10} 138 {x} 158C{x-m:.0f} {158+m*.25:.0f} {A} {max(168, 158+m*.3):.0f} {A} {T0}L499 {T0}Z")
    return [union(half(r), move(half(l), a=-1, x=1000)), pill(hw, 0, 78)]
def canto(hw, y0, y1):
    """Disco de canto redondeado."""
    m, x = (y0+y1)/2, 500+hw
    return sym(f"M499 {y0}L{x-46} {y0}C{x-16} {y0} {x} {m-15} {x} {m}C{x} {m+15} {x-16} {y1} {x-46} {y1}L499 {y1}Z")
def pie(hw, f, b, y):
    """Domo y cuello de un solo trazo: pasa por el semiancho f a la altura T0 y llega con semiancho b a la altura y."""
    R = 500+hw; x = R-76; F = 500+f; d, e = x-F, f-b
    return sym(f"M499 72L{R-24} 72C{R-2} 92 {R-6} 138 {x} 156C{x-d*.4:.0f} {156+d*.103:.0f} {F+d*.3:.0f} {T0-min(14, d*.14):.0f} {F} {T0}"
               f"C{F-e*.45:.0f} {T0+14*e/d*1.3:.0f} {500+b} {T0+(y-T0)*.45:.0f} {500+b} {y}L499 {y}Z")
def final(r, lines):
    b = minus(r["sil"], lines); return dict(r, black=b, open=b, body=minus(inner(r["sil"]), lines))
def torneada(parts, hw, st, white=(), black=(), rules=(), collar=None, bola=None, neto=True):
    """collar: semiancho y centro del disco, y semiancho del aro de encima. bola: remate del color contrario."""
    cuerpo, rules = [pie(hw, st[0]+48, *st)], list(rules)
    if collar:
        c, y, c2 = collar; cuerpo += [pill(c, y-36, y+46), pill(c2, y+17, y+99)]; rules += [(y-45, st[0]-22), (y+40, c2-34), (y+83, c2-40)]
    r = blanca([pill(hw, 0, 78), *cuerpo, *parts], [line(f"M0 {T0}L1000 {T0}", W)], cuts=white, roce=(W+2, 18), neto=neto)
    lines = [*black, *(rule(*z) for z in rules), rule(T0, st[0]+14), rule(75, hw-76)]
    if bola:
        x, y, R = bola; r["white"] = union(r["white"], circle(x, y, R-4)); lines.append(circle(x, y, R-19))
    return final(r, union(*lines))

# --- Caballo -------------------------------------------------------------------------------------------------
# Trazado en las coordenadas del boceto (y hacia abajo); esto las lleva a las de la casilla.
KX, KY = .475, .44; X0, Y0 = 500-596*KX, 807
def q(x, y): return X0+x*KX, Y0-y*KY
CUERPO = ("M320 62C370 50 500 50 560 52C660 56 725 82 790 122C965 225 1092 390 1110 620C1108 750 1075 850 1040 920C1012 975 1006 1010 1010 1045"
          "C1022 1130 1056 1190 1102 1240C1090 1290 1065 1325 1040 1362L985 1445L285 1445C235 1405 212 1360 180 1325C180 1270 186 1225 200 1180C232 1060 262 985 290 905"
          "C294 866 272 852 222 842C216 824 206 812 192 814C178 826 166 828 150 822C122 812 110 790 118 762C120 728 106 710 78 698C66 676 76 654 92 632C150 520 200 405 248 310C272 262 298 222 330 188Z")
BANDA = ((700, 66), (812, 190), (896, 370), (926, 570), (912, 750), (872, 910), (858, 1060), (888, 1200), (966, 1340))      # borde interior de la crin
def suavizada(ps, n=40):
    o = []
    for i in range(len(ps)-1):
        a, b, c, e = ps[max(i-1, 0)], ps[i], ps[i+1], ps[min(i+2, len(ps)-1)]
        for t in (j/n for j in range(n)):
            o.append(tuple(.5*(2*b[z]+(c[z]-a[z])*t+(2*a[z]-5*b[z]+4*c[z]-e[z])*t*t+(3*b[z]-a[z]-3*c[z]+e[z])*t**3) for z in (0, 1)))
    return o+[ps[-1]]
def knight():
    body = move(P(CUERPO), a=KX, d=-KY, x=X0, y=Y0)
    body = inter(union(body, stroked(body, 26)), rect(0, T0-29, 1000, 900))      # el contorno queda centrado en la línea del boceto
    def lines(w):
        neg = w != LW; g = .93 if neg else 1                                      # en la negra las líneas no tocan el borde
        t = lambda ps, *ws: trazo([q(*z) for z in ps], [w*k for k in ws])
        o = [drop(*q(168, 692), 10*g, *q(188, 640)), circle(*q(350, 340), 25*g),
             t(((236, 800) if neg else (222, 822), (256, 762), (312, 716)), 1, .8, .4),                            # boca
             t(((742, 392), (736, 490), (672, 566), (570, 610), (470, 664)), .35, .9, 1.1, .4),                    # quijada
             t(((352, 186) if neg else (326, 194), (420, 154), (510, 118), (570, 96) if neg else (590, 88)), 1, .9, .5),      # copete
             t(((470, 226), (520, 240), (566, 246)), .4, 1),                                                       # oreja
             t(((566, 246), (630, 180), (690, 118) if neg else (712, 96)), 1, .9, .9),
             t(((520, 740), (440, 900), (350, 1080), (280, 1230)), .35, 1, .35),                                   # cuello
             t(((738, 122), *BANDA[1:-1], (940, 1296)) if neg else BANDA, 1, .95, .95, 1)]
        b = suavizada(BANDA); l = [0]                                             # dientes de la crin, a distancias iguales
        for u, v in zip(b, b[1:]): l.append(l[-1]+math.dist(u, v))
        for i in range(1 if neg else 0, 8):
            j = next(k for k, x in enumerate(l) if x >= l[-1]*(i+1.25)/9.1); (x0, y0), (x, y), (x1, y1) = b[j-1:j+2]
            h = math.hypot(x1-x0, y1-y0); nx, ny = (y1-y0)/h, (x0-x1)/h + .18; h = math.hypot(nx, ny)
            e, d = (0, 104) if neg else (6, 190)
            o.append(t([(x+nx/h*m, y+ny/h*m) for m in (d, (e+d)/2, e)], .85, .85))
        return o
    x0, _, x1, _ = inter(body, rect(0, T0-1, 1000, T0+1)).bounds
    r = blanca([pill(312, 0, 78), inter(base(312, 500-x0, x1-500)[0], rect(0, 72, 1000, 900)), body], cuts=lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), line(f"M{x0+42:.0f} {T0+4}L{x1-42:.0f} {T0+4}", LB, True), rule(71, 236)))

# --- Las demás -----------------------------------------------------------------------------------------------
REY = sym("M499 440L592 440C598 520 634 584 664 632C690 680 672 712 622 720C580 728 540 730 499 730Z")
# Muescas de la corona: distancia al eje arriba, cuánto se abren abajo, comba hacia fuera y altura de abajo. Siguen la redondez del cuenco.
def muescas(w, y0, dy=0):
    return [line(f"M{500+g*x} {y0}Q{500+g*(x+d/2+2*c):.0f} {(y0+y)/2:.0f} {500+g*(x+d)} {y-dy}", w, True) for x, d, c, y in ((186, 5, 9, 530), (62, 2, 5, 522)) for g in (-1, 1)]
DAMA = sym("M499 430L588 430C590 496 612 532 652 548C700 568 702 654 644 658C600 662 550 663 499 663Z")
HUEVO = sym("M499 400L566 400C574 470 620 522 620 590C620 664 562 706 499 706Z")
ALM = union(*(rect(x-29, 684, x+29, 900) for x in (412, 588)))

# Cabezas ampliadas a la medida de Ébano, sobre collares más bajos; los grosores de línea no cambian.
rey, dama, huevo = agranda(440, 352, 1.52, 1.2)[0], agranda(430, 352, 1.62, 1.19)[0], agranda(400, 314, 1.62, 1.24)[0]
SET = {
 "king": torneada([soft(rey(REY), 6), circle(500, 748, 64)], 322, (116, 268), collar=(208, 284, 184), bola=(500, 748, 64)),
 "queen": torneada([oval(500, 606, 178, 104), soft(dama(DAMA), 5), circle(500, 750, 62)], 322, (116, 268), collar=(204, 284, 180),
                   white=muescas(LW, 600), black=[*muescas(LB, 592, 4), rule(604, 206)]),
 "knight": knight(),
 "rook": torneada([pill(218, 464, 565), soft(minus(rect(238, 536, 762, 754), ALM), 10)], 316, (152, 500), rules=[(545, 188), (455, 114)]),
 "pawn": torneada([pill(150, 362, 442), circle(500, 545, 132)], 262, (74, 384), black=[bajo(545, 132, 62)], rules=[(353, 46)]),
}
SET = perspectiva(SET, PERFIL)

# --- Alfil, con sus listones ---
from estilos.listones import alfil, espejo, liston
# Dos arcos sobrios de punta redonda. La bolita sigue siendo del color contrario.
_l = liston([(478, 120, 1), (590, 50), (730, 46), (860, 96)]); _l = union(_l, circle(860, 96, 42))
SET["bishop"] = alfil([pill(168, 208, 290), pill(146, 262, 340), soft(huevo(HUEVO), 5), circle(500, 731, 56)], [espejo(_l), _l],
                      (((112, 160), (190, 108), (258, 170), (320, 138)), ((0, 1), (345, 1), (440, 0))), a=100, y=226, rules=[(199, 72), (282, 112), (341, 92)], bola=(500, 731, 56))
