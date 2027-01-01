"""Adria: juego torneado de tipo Dubrovnik. Los discos se ven ligeramente desde arriba y la bolita del alfil es del color contrario."""
import math
import pathops
from fontTools.pens.basePen import decomposeQuadraticSegment
from geometria import *
from estilos.ebano import LW, LB, blanca, pill, rule, soft
from estilos.boj import trazo, oval

T0 = 188                     # altura de la base abombada

# --- Perspectiva ---------------------------------------------------------------------------------------------
def suave(t, y):
    """Valor a la altura y de una tabla de pares (altura, valor), con transiciones suaves."""
    if y <= t[0][0]: return t[0][1]
    for (a, u), (b, v) in zip(t, t[1:]):
        if y <= b: z = (y-a)/(b-a); return u + (v-u)*z*z*(3-2*z)
    return t[-1][1]
def curvar(p, f):
    """Cada punto sube f(y)·x², con x medida desde el eje: las rectas horizontales quedan como arcos."""
    r = pathops.Path(); pen = r.getPen(); u = ini = None
    def punto(c, t):
        while len(c) > 1: c = [tuple(a[k]+(b[k]-a[k])*t for k in (0, 1)) for a, b in zip(c, c[1:])]
        x, y = c[0]; return x, y + f(y)*(x-500)**2
    def tramo(*c):
        n = max(2 if len(c) > 3 else 1, math.ceil(math.dist(c[0], c[-1])/50))
        for i in range(n):
            a, m, b = (punto(c, (i+h)/n) for h in (0, .5, 1))
            pen.qCurveTo(tuple(2*m[k]-(a[k]+b[k])/2 for k in (0, 1)), b)
    for o, ps in p.segments:
        if o == "moveTo": u = ini = ps[0]; pen.moveTo(punto(ps, 0))
        elif o == "lineTo": tramo(u, ps[0]); u = ps[0]
        elif o == "curveTo": tramo(u, *ps); u = ps[-1]
        elif o == "qCurveTo":
            for c, b in decomposeQuadraticSegment(ps): tramo(u, c, b); u = b
        else:
            if math.dist(u, ini) > .01: tramo(u, ini)
            pen.closePath()
    return r
# Por pieza: semiancho a cada altura y fuerza de la curva. Las cabezas redondas no se curvan.
PERFIL = {
 "king": (((150, 320), (200, 240), (386, 184), (450, 142)), ((470, 1), (560, 0))),
 "queen": (((150, 320), (200, 236), (374, 180), (440, 138), (560, 138), (640, 190)), ((0, 1),)),
 "bishop": (((150, 300), (200, 200), (344, 154), (400, 112)), ((430, 1), (520, 0))),
 "knight": (((150, 310), (200, 230)), ((205, 1), (290, 0))),
 "rook": (((150, 314), (200, 220), (480, 160), (560, 190)), ((560, 1), (744, .35))),
 "pawn": (((150, 260), (200, 180), (380, 150)), ((430, 1), (480, 0))),
}
def perspectiva(n, g):
    """Un disco de semiancho h baja .085·h en el centro."""
    h, k = PERFIL[n]; f = lambda y: .085*suave(k, y)/suave(h, y)
    return {a: curvar(b, f) if b is not None else b for a, b in g.items()}

# --- Torneado ------------------------------------------------------------------------------------------------
def base(hw, l, r):
    """Peana y base abombada de semiancho hw; el hombro termina en l y r, a la altura T0."""
    def half(a):
        R = 500+hw; x = R-86; A = 500+a; m = (x-A)*.5
        return P(f"M499 56L{R-52} 56C{R-4} 76 {R-10} 138 {x} 158C{x-m:.0f} {158+m*.25:.0f} {A} {max(168, 158+m*.3):.0f} {A} {T0}L499 {T0}Z")
    return [union(half(r), move(half(l), a=-1, x=1000)), pill(hw, 0, 78)]
def fuste(a, b, y):
    """Fuste cóncavo: nace en un aro de semiancho a sobre la base y llega con semiancho b a la altura y."""
    return sym(f"M499 {T0-15}L{500+a-6} {T0-15}C{500+a+14} {T0-15} {500+a+14} {T0+17} {500+a-4} {T0+22}"
               f"C{500+b+(a-b)*.42:.0f} {T0+50} {500+b+6} {T0+(y-T0)*.62:.0f} {500+b} {y}L499 {y}Z")
def final(r, lines):
    b = minus(r["sil"], lines); return dict(r, black=b, open=b, body=minus(inner(r["sil"]), lines))
def torneada(parts, hw, a, st, white=(), black=(), rules=(), collar=None, bola=None):
    """collar: semiancho y centro del disco, y semiancho del aro de encima. bola: remate del color contrario."""
    parts, rules = [fuste(a, *st), *parts], list(rules)
    if collar:
        c, y, c2 = collar; parts += [pill(c, y-36, y+36), pill(c2, y+22, y+88)]; rules += [(y-45, st[0]-22), (y+40, c2-34)]
    r = blanca([*base(hw, a-26, a-26), *parts], cuts=white)
    lines = [*black, *(rule(*z) for z in rules), rule(T0-10, a-62), rule(71, hw-76)]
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
    r = blanca([*base(312, 500-x0, x1-500), body], cuts=lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), line(f"M{x0+42:.0f} {T0+4}L{x1-42:.0f} {T0+4}", LB, True), rule(71, 236)))

# --- Las demás -----------------------------------------------------------------------------------------------
REY = sym("M499 440L592 440C598 520 634 584 664 632C690 680 672 712 622 720C580 728 540 730 499 730Z")
# Muescas de la corona: distancia al eje arriba, cuánto se abren abajo, comba hacia fuera y altura de abajo. Siguen la redondez del cuenco.
def muescas(w, y0, dy=0):
    return [line(f"M{500+g*x} {y0}Q{500+g*(x+d/2+2*c):.0f} {(y0+y)/2:.0f} {500+g*(x+d)} {y-dy}", w, True) for x, d, c, y in ((117, 3, 6, 590), (38, 1, 4, 584)) for g in (-1, 1)]
DAMA = sym("M499 430L588 430C590 496 612 532 652 548C700 568 702 654 644 658C600 662 550 663 499 663Z")
HUEVO = sym("M499 400L566 400C574 470 620 522 620 590C620 664 562 706 499 706Z")
ALM = union(*(rect(x-23, 690, x+23, 900) for x in (426, 574)))

SET = {
 "king": torneada([circle(500, 776, 54), soft(REY, 6)], 322, 226, (104, 360), collar=(184, 386, 142)),
 "queen": torneada([circle(500, 752, 49), oval(500, 650, 112, 76), soft(DAMA, 5)], 322, 222, (102, 350), collar=(180, 374, 138),
                   white=muescas(LW, 640), black=muescas(LB, 632, 4)),
 "bishop": torneada([circle(500, 742, 48), soft(HUEVO, 5)], 304, 186, (82, 320), collar=(154, 344, 112), bola=(500, 742, 48)),
 "knight": knight(),
 "rook": torneada([pill(168, 500, 566), soft(minus(rect(300, 552, 700, 744), ALM), 10)], 316, 210, (142, 520), rules=[(560, 150), (491, 104)]),
 "pawn": torneada([circle(500, 560, 128), pill(150, 370, 442)], 262, 170, (74, 390), rules=[(451, 40), (361, 46)]),
}
SET = {n: perspectiva(n, g) for n, g in SET.items()}

