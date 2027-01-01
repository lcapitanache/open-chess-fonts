"""Penacho: platillos de canto afilado, cabezas en cono y un caballo de crin en plumas."""
from geometria import *
from estilos.ebano import blanca, LB, LW, rule, bajo, soft, W
from estilos.boj import trazo
from estilos.adria import canto, final
from estilos.perspectiva import perspectiva

T0 = 160                     # altura de la base: zócalo y toro
def platillo(a, y0, y1):
    """Disco de canto afilado, como un plato."""
    m = (y0+y1)/2+6; return soft(sym(f"M499 {y0}L{500+a*.6:.0f} {y0}C{500+a*.8:.0f} {y0+4} {500+a*.9:.0f} {m-14} {500+a} {m}C{500+a*.9:.0f} {m+14} {500+a*.8:.0f} {y1-3} {500+a*.6:.0f} {y1}L499 {y1}Z"), 7)
def remate(a, y0, y1, e=83):
    """Redondea los extremos de la franja blanca de un platillo cubierto por la pieza de encima."""
    return minus(inset(platillo(a, y0, y1), 4), rect(500-a+e, y0+27, 500+a-e, y1-27, 13))
def base(hw): return [platillo(hw, 0, 84), canto(hw-44, 55, T0)]
def fuste(a, b, y): return sym(f"M499 {T0-W}L{500+a} {T0-W}C{500+b+(a-b)*.5:.0f} {T0+(y-T0)*.14:.0f} {500+b} {T0+(y-T0)*.5:.0f} {500+b} {y}L499 {y}Z")
def pieza(partes, hw, st, white=(), black=(), rules=()):
    """st: semianchos del fuste y su altura."""
    r = blanca([*base(hw), fuste(*st), *partes], [*white, remate(hw, 0, 84)], roce=(18, 18), neto=True, suelo=0)
    return final(r, union(*black, *(rule(*z) for z in rules), rule(T0-14, st[0]-44), rule(70, hw-128)))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 1.05, 1.04
def q(x, y, *e): return (500+(x-1002)*SX, T0-6+(815-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CONTORNO = [(884,836,1), (876,792), (880,746,1), (853,740), (836,717), (830,685), (818,645), (804,605), (794,566), (786,524), (778,492), (752,454), (734,408), (744,342,1), (784,368), (812,424,1),
            (798,372), (814,326), (842,286), (872,250,1), (888,284), (890,322,1), (916,284), (950,250), (992,222,1), (1008,258), (1010,306,1), (1042,280), (1076,260), (1112,246,1), (1106,290), (1088,332,1),
            (1110,310), (1134,284), (1162,266,1), (1172,308), (1164,356,1), (1196,330), (1230,328), (1262,352,1), (1256,404), (1222,456,1), (1260,456), (1298,478,1), (1276,524), (1228,556,1),
            (1268,572), (1292,606), (1296,644,1), (1244,652), (1194,650,1), (1168,676), (1140,716), (1122,764), (1122,836,1)]
HUECO = [(994,538), (1010,548), (1012,576), (1001,604), (982,625), (966,614), (965,586), (974,555)]
def knight():
    s = P(curva(g(CONTORNO))+"Z"); s = minus(union(s, stroked(s, 10)), P(curva([*g(HUECO), q(*HUECO[0])])+"Z")); s = inter(s, rect(0, T0-W, 1000, 905))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1; j = 1 if neg else 1.15      # j: la blanca lleva más gruesa la quijada, que por dentro del contorno parece más fina
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(845, 551)
        return [circle(x, y, 13*f), T([(834,517),(834,534),(836,553),(840,568),(845,582)], .4, .85, 1.1, .85, .4),     # pupila y párpado
                circle(*q(873, 700), 9*f),                                                                      # nariz
                T([(903 if neg else 884,750),(926,752),(960,746),(953,702),(928,664)], j, j, j, j, .5*j),                       # hocico
                T([(1000,645) if neg else (980,632),(1019,654),(1012,696),(980,680),(952,662)], j, j, j, j, .5*j),                     # barbilla, suelta
                *([T([(760,396),(768,420),(786,446)], .5, .9, .4)] if neg else []),                              # oreja
                T([(912,432),(956,446),(977,486),(975,523) if neg else (977,532)], .4, j, j, .5*j),                                     # carrillo
                T([(840,408),(920,402),(1010,416),(1078,458),(1112,520),(1128,590),(1152,640)], .5, 1, 1, 1, 1, 1, .6),   # nacimiento de la crin
                T([(858,384),(857,352),(862,325)], .8, 1, .4), T([(916,376),(940,336),(964,296)], .8, 1, .4),   # plumas
                T([(1000,386),(1036,348),(1064,316)], .8, 1, .4), T([(1080,420),(1112,376),(1130,338)], .8, 1, .4),
                T([(1130,474),(1178,432),(1212,390)], .8, 1, .4), T([(1146,534),(1196,516),(1242,498)], .8, 1, .4), T([(1160,594),(1208,598),(1246,612)], .8, 1, .4)]
    r = blanca([*base(300), s], [*lines(LW), remate(300, 0, 84)], roce=(18, 18), neto=True, suelo=0)
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0-14, 96), rule(70, 172)))

# --- Las demás ---
CUELLO = [platillo(224, 286, 372), canto(150, 343, 414)]
JUNTAS = [(292, 46), (358, 106), (400, 72)]
CONO = soft(sym("M499 385L606 385L752 590C758 609 752 619 735 625L545 668L499 668Z"), 5)
CRUZ = soft(sym("M499 639L556 639C544 670 540 690 541 706C562 706 588 700 626 680L604 745L626 810C588 790 562 784 541 784C540 802 546 822 560 846L499 846Z"), 3)
CORONA = soft(sym("M499 385L606 385C626 486 688 606 796 742C746 698 678 682 618 732C588 684 546 680 499 680Z"), 4)
ALMENAS = union(P("M378 690L426 690L420 900L362 900Z"), P("M622 690L574 690L580 900L638 900Z"))
FESTON = lambda w: union(*(trazo(puntos(p), [w*.5, w, w*.5]) for p in ([(337,629),(370,610),(402,634)], [(425,638),(500,598),(575,638)], [(598,634),(630,610),(663,629)])))   # ondas de la corona
CABEZA = soft(minus(sym("M499 471L690 471L756 776L499 776Z"), ALMENAS), 6)
SET = {
 "king": pieza([*CUELLO, CONO, CRUZ], 306, (164, 76, 314), rules=JUNTAS),
 "queen": pieza([*CUELLO, CORONA, circle(500, 722, 69)], 306, (164, 76, 314), white=[FESTON(LW)], black=[FESTON(LB)], rules=JUNTAS),
 "knight": knight(),
 "rook": pieza([platillo(232, 414, 500), CABEZA], 304, (180, 130, 440), white=[remate(232, 414, 500, 76)], rules=[(420, 92), (486, 146)]),
 "pawn": pieza([platillo(184, 358, 444), circle(500, 551, 136)], 266, (144, 54, 386), black=[bajo(551, 136, 62)], rules=[(364, 30)]),
}
PERFIL = {
 "king": (((70, 306), (140, 262), (292, 224), (358, 150), (400, 120)), ((0, 1), (414, 1), (660, 0))),
 "queen": (((70, 306), (140, 262), (292, 224), (358, 150), (400, 120)), ((0, 1), (414, 1), (660, 0))),
 "knight": (((70, 300), (140, 256)), ((T0, 1), (270, 0))),
 "rook": (((70, 304), (140, 260), (456, 232), (560, 250)), ((560, 1), (776, .35))),
 "pawn": (((70, 266), (140, 222), (380, 184)), ((0, 1), (900, 1)), (551, 136)),
}
SET = perspectiva(SET, PERFIL)

# --- Alfil, con sus listones ---
from estilos.listones import alfil, espejo, liston
# Listones que se alzan como plumas, de punta afilada.
_l = liston([(478, 120, 1), (580, 54), (700, 58), (800, 96), (880, 152)], P("M806 40L896 196L1000 196L1000 40Z"))
MITRA = soft(sym("M499 311L590 311L712 486C718 500 716 508 706 518L542 690L499 690Z"), 4)
TAJO = P("M338 608L372 638L486 446L460 428Z")
SET["bishop"] = alfil([platillo(198, 202, 288), canto(146, 259, 340), soft(minus(MITRA, TAJO), 6), circle(500, 726, 58)], [espejo(_l), _l],
                      (((112, 160), (190, 108), (258, 198), (325, 120)), ((0, 1), (345, 1), (500, 0))), a=100, y=226, rules=[(195, 72), (274, 104), (326, 90)])
