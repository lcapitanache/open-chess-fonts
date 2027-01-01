"""Boj: juego torneado de base abombada, con collarines, y un caballo de crin suelta que termina en un rizo."""
import math
from geometria import *
from estilos.ebano import LW, LB, W, bajo, blanca, cross, pill, rule, soft
from estilos.perspectiva import perspectiva

T0 = 188                     # altura de la base abombada

def base(hw, left, right):
    """Peana y base abombada de semiancho hw. El hombro termina en left y right, justo donde empieza el cuerpo."""
    def half(a):
        r = 500+hw; return P(f"M499 56L{r-52} 56C{r-10} 74 {r-14} 130 {r-78} 152C{(r-78)*.65+(500+a)*.35:.0f} 164 {500+a+6} 172 {500+a} {T0}L499 {T0}Z")
    return [union(half(right), move(half(left), a=-1, x=1000)), pill(hw, 0, 78)]
def waist(a, b, y):
    """Cintura del torneado: semiancho a junto a la base y b a la altura y."""
    return sym(f"M499 {T0-29}L{500+a} {T0-29}L{500+a} {T0}C{500+b+8} {T0+(y-T0)*.4:.0f} {500+b} {T0+(y-T0)*.7:.0f} {500+b} {y}L499 {y}Z")
def oval(x, y, a, b): return move(circle(0, 0, 100), a=a/100, d=b/100, x=x, y=y)
def pieza(parts, hw, a, white=(), black=(), rules=(), collar=None):
    """La negra es la silueta de la blanca con las líneas vaciadas. a: semiancho del cuerpo en la base; collar: semiancho, centro y filetes de arriba y abajo."""
    cuerpo, parts, rules = [waist(a, *parts[0])], parts[1:], list(rules)
    if collar:
        c, y = collar[:2]; cuerpo.append(pill(c, y-39, y+39)); rules += [(y+47, collar[2])]*(collar[2] > 0)+[(y-47, collar[3])]
    r = blanca([*base(hw, a, a)[::-1], *cuerpo, *parts], cuts=white, roce=(18, 18))
    lines = union(*black, *(rule(*q) for q in rules), rule(T0+4, a-42), rule(71, hw-76))
    b = minus(r["sil"], lines)
    return dict(r, black=b, open=b, body=minus(inner(r["sil"]), lines))

# --- Caballo -------------------------------------------------------------------------------------------------
def trazo(ps, ws):
    """Curva suave que pasa por los puntos ps con los anchos ws (repartidos por igual) y puntas redondas."""
    n = len(ps)
    def half(i):
        t = i*(len(ws)-1)/(n-1); j = int(t); return (ws[j] + (ws[min(j+1, len(ws)-1)]-ws[j])*(t-j))/2
    def side(g):
        q = []
        for i, (x, y) in enumerate(ps):
            (x0, y0), (x1, y1) = ps[max(i-1, 0)], ps[min(i+1, n-1)]; d = math.hypot(x1-x0, y1-y0)
            q.append((x - g*(y1-y0)/d*half(i), y + g*(x1-x0)/d*half(i)))
        return q
    def curve(q):
        o = ""
        for i in range(n-1):
            a, b, c, d = q[max(i-1, 0)], q[i], q[i+1], q[min(i+2, n-1)]
            o += f"C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(d[0]-b[0])/6:.1f} {c[1]-(d[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}"
        return o
    a, b = side(1), side(-1)[::-1]
    return union(P(f"M{a[0][0]:.1f} {a[0][1]:.1f}{curve(a)}L{b[0][0]:.1f} {b[0][1]:.1f}{curve(b)}Z"), circle(*ps[0], ws[0]/2), circle(*ps[-1], ws[-1]/2))

# El caballo está trazado en las coordenadas del boceto (y hacia abajo); esto las lleva a las de la casilla.
K = .402; X0, Y0 = 192-58*K, 789+70*K
def q(x, y): return X0+x*K, Y0-y*K
CUERPO = ("M58 158C95 180 130 205 168 218C215 232 270 234 318 240C340 160 400 98 452 97C515 95 555 120 573 177C630 110 700 70 760 70"
          "C820 76 858 115 866 160C925 122 980 108 1040 109C1110 122 1162 180 1170 248C1235 240 1295 272 1332 330C1372 390 1380 440 1360 492"
          "C1440 488 1500 520 1532 570C1580 630 1594 690 1590 780C1574 890 1490 990 1374 992C1392 1032 1452 1058 1454 1096"
          "C1448 1140 1400 1160 1350 1215C1286 1284 1240 1360 1236 1480C1236 1540 1246 1590 1256 1645L576 1645C562 1590 566 1510 580 1460"
          "C604 1370 652 1270 688 1195C698 1140 640 1050 640 950L640 880C636 850 612 842 590 843C530 855 470 940 444 1000"
          "C424 1050 424 1086 432 1106C452 1142 488 1166 486 1206C440 1212 412 1246 396 1304L232 1304C214 1256 176 1226 146 1204"
          "C120 1180 130 1130 146 1080C166 1000 180 930 176 850C170 790 140 740 140 690C142 655 152 626 168 602"
          "C112 600 66 570 64 522C66 476 110 448 180 442C196 420 196 390 184 366C128 318 74 250 58 158Z")
# Cada línea: puntos, anchos relativos y cuánto se acorta en la negra, donde no debe tocar el borde.
LINEAS = [(((612, 836), (656, 776), (676, 700), (664, 615), (622, 536), (568, 492), (508, 466)), (1.2, 1, .8, .35), 34),               # quijada
          (((318, 244), (386, 262), (432, 300), (470, 350)), (1.1, .9, .35), 40),                                                  # oreja
          (((818, 948), (834, 1040), (824, 1160), (800, 1265), (778, 1350)), (.35, 1, .35), 0),                                    # cuello
          (((1380, 990), (1310, 955), (1250, 890), (1190, 780), (1130, 690), (1060, 636), (988, 617)), (1.25, 1.1, .8, .35), 37),  # crin
          (((580, 160), (545, 215), (514, 256), (480, 290)), (1.1, .9, .5), 46),
          (((874, 146), (800, 206), (730, 262), (692, 330), (632, 392), (542, 420)), (1.1, 1, .9, .35), 52),
          (((1182, 238), (1090, 270), (1000, 304), (944, 368), (870, 412), (770, 436), (660, 436)), (1.1, 1, .9, .35), 52),
          (((1412, 676), (1414, 632), (1470, 614), (1514, 670), (1492, 742), (1424, 764), (1362, 705), (1330, 610), (1304, 515),    # rizo
            (1250, 446), (1180, 444), (1110, 494), (1030, 514), (950, 490), (864, 466)), (.9, 1, 1, 1, 1, .85, .35), 0)]
def knight():
    body = move(P(CUERPO), a=K, d=-K, x=X0, y=Y0)
    body = inter(union(body, stroked(body, 26)), rect(0, T0-29, 1000, 900))      # el contorno queda centrado en la línea del boceto
    def ojo(g):
        """Círculo con un corte recto del lado de la frente."""
        x, y = q(268, 778); r = 27*g; s, c = math.sin(math.radians(12)), math.cos(math.radians(12))
        p = [(x-c*t+s*m, y+s*t+c*m) for t, m in ((.42*r, -90), (.42*r, 90), (.42*r+90, 90), (.42*r+90, -90))]
        return opened(minus(circle(x, y, r), P("M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in p) + "Z")), 3)
    def lines(w):
        g = 1 if w == LW else .93
        o = [move(drop(*q(226, 1186), 11*g, *q(250, 1134)), x=12 if w == LW else 0, y=10 if w == LW else 0), ojo(g)]
        for ps, ws, d in LINEAS:
            if d and w == LB:
                (x, y), (u, v) = ps[:2]; f = d/math.hypot(u-x, v-y); ps = ((x+(u-x)*f, y+(v-y)*f), *ps[1:])
            o.append(trazo([q(*z) for z in ps], [w*t for t in ws]))
        return o
    x0, _, x1, _ = inter(body, rect(0, T0-1, 1000, T0+1)).bounds
    r = blanca([*base(322, 500-x0, x1-500)[::-1], body], cuts=lines(LW), roce=(18, 18))
    cut = union(inter(union(*lines(LB)), inset(r["sil"], 13)), line(f"M{x0+42:.0f} {T0+4}L{x1-42:.0f} {T0+4}", LB, True), rule(71, 246))
    r["white"] = union(r["white"], circle(782, 565, 9))     # cierra un hueco diminuto junto al rizo
    b = minus(r["sil"], cut)
    return dict(r, black=b, open=b, body=minus(inner(r["sil"]), cut))

# --- Las demás -----------------------------------------------------------------------------------------------
CUP = sym("M499 342L618 342C640 470 676 560 728 640C676 664 590 676 499 676Z")
SLOT = move(union(rect(-22, 0, 22, 500), circle(0, 0, 22)), a=.829, b=.559, c=-.559, d=.829, x=485, y=530)
MITRE = sym("M499 320L590 320C648 372 674 450 650 528C626 606 564 648 526 712L499 712Z")
CORONET = sym("M499 342L618 342C634 440 666 512 746 570C750 576 748 582 740 585C706 598 676 588 654 560C636 598 590 602 566 568C550 596 526 606 499 606Z")
WAVES = "M374 578C396 588 420 584 434 562C450 586 474 596 500 596C526 596 550 586 566 562C580 584 604 588 626 578"
CRENELS = union(*(rect(x-24, 672, x+24, 900) for x in (430, 570)))
def king(top):
    return pieza([(104, 330), move(top, d=.9, y=30), soft(CUP, 5)], 330, 176, collar=(192, 332, 100, 84),
                 white=[line("M268 630C400 606 600 606 732 630", W, True)], black=[line("M332 620C434 607 566 607 668 620", LB, True)])

SET = {
 "pawn": pieza([(82, 372), circle(500, 539, 142)], 262, 132, collar=(160, 386, 0, 60), black=[bajo(539, 142, 64)]),
 "rook": pieza([(134, 520), pill(184, 482, 576), soft(minus(rect(286, 556, 714, 744), CRENELS), 6)], 322, 178, rules=[(568, 161), (473, 106)]),
 "bishop": pieza([(92, 320), soft(minus(MITRE, SLOT), 7), circle(500, 734, 56)], 312, 160, collar=(168, 310, 86, 72)),
 "queen": pieza([(104, 330), oval(500, 584, 145, 126), soft(CORONET, 5), circle(500, 737, 56)], 330, 176, collar=(192, 332, 100, 84),
                black=[line(WAVES, LB, True)]),
 "king": king(cross(45, 120, 62, 70)),
 "knight": knight(),
}
# La cruz del rey negro es más fina: maciza, con la forma de la blanca se vería más pesada.
_b = king(cross(32, 110, 53, 58))
SET["king"].update(black=_b["black"], open=_b["open"], body=_b["body"], bsil=_b["sil"])

# Perspectiva: semiancho a cada altura y fuerza de la curva (1 en la base y los collarines, 0 en las cabezas).
SET = perspectiva(SET, {
 "pawn": (((60, 258), (260, 150), (386, 160)), ((0, 1), (900, 1)), (539, 142)),
 "rook": (((60, 320), (270, 185), (480, 150), (560, 200)), ((560, 1), (744, .35))),
 "bishop": (((60, 310), (270, 168)), ((350, 1), (440, 0))),
 "knight": (((60, 320), (270, 190)), ((205, 1), (290, 0))),
 "queen": (((60, 328), (270, 190)), ((370, 1), (460, 0))),
 "king": (((60, 328), (270, 190)), ((370, 1), (460, 0))),
})
