"""Viena: juego de café vienés. Base en campana con aro volado, remates en gota y alfil con el sombrero del color contrario."""
from geometria import *
from estilos.ebano import LW, LB, blanca, rule, soft
from estilos.boj import trazo, oval
from estilos.adria import final
from estilos.perspectiva import perspectiva

ARO = 196                    # altura del aro volado que remata la campana
def campana(hw, a):
    """Base en campana, sin peana: nace redondeada y se recoge en una cintura, bajo el aro de semiancho a."""
    R, c = 500+hw, 500+a-46
    return sym(f"M499 0L{R-34} 0C{R-8} 0 {R} 18 {R} 46C{R} 112 {c+30} 108 {c} 184L499 184Z")
def canto(hw, y0, y1):
    """Disco de canto redondeado."""
    m, x = (y0+y1)/2, 500+hw
    return sym(f"M499 {y0}L{x-46} {y0}C{x-16} {y0} {x} {m-15} {x} {m}C{x} {m+15} {x-16} {y1} {x-46} {y1}L499 {y1}Z")
def aro(a): return canto(a, ARO-32, ARO+31)
def clara(partes, cortes=(), w=26, l=17):
    """Blanca sin masas negras: un contorno exterior y, entre pieza y pieza, una sola línea fina."""
    r = blanca(partes, wcuts=cortes); s = r["sil"]; o = partes[0]; o = stroked(o, l)
    for p in partes[1:]: o = union(minus(o, p), stroked(p, l))
    r["white"] = union(inter(s, stroked(s, 2*w)), inter(s, union(o, *cortes))); return r
def fuste(a, b, y):
    return sym(f"M499 {ARO+8}L{500+a} {ARO+8}C{500+b+(a-b)*.45:.0f} {ARO+34} {500+b+5} {ARO+(y-ARO)*.5:.0f} {500+b} {y}L499 {y}Z")
def torneada(parts, hw, a, st, white=(), black=(), rules=(), collar=None, moldura=None, sombrero=None):
    """collar: semiancho y centro del disco. sombrero: remate del color contrario.
    Fuste, aro y collar van fundidos: solo llevan línea la cabeza y la campana."""
    pie = union(fuste(a-44, *st), aro(a)); rules = list(rules)
    if moldura: pie = union(pie, moldura)
    if collar: c, y = collar; pie = union(pie, canto(c, y-36, y+34)); rules.append((y+32, st[0]-34))
    r = clara([campana(hw, a), pie, *parts], white)
    o = [*black, *(rule(*z) for z in rules), rule(ARO-41, a-76)]
    if sombrero: r["white"] = union(r["white"], sombrero); o.append(sombrero)
    return final(r, union(*o))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 2.0, 1.53
def q(x, y, *e): return (500+(x-211)*SX, ARO+20+(766-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CUERPO = [(137,772,1),(136,759,1),(122,742),(112,725),(108,706),(115,688),(132,661),(154,630),(174,600),(190,574),(199,554),(195,545,1),(181,545),(164,554),(149,564),(143,572),(147,582),(152,592,1),(136,597),(124,616,1),
          (112,606,1),(118,590),(121,576,1),(110,576,1),(99,597,1),(82,589,1),(78,574),(75,557,1),(85,543),(97,520),(111,490),(123,464),(139,447,1),
          (140,430),(147,412),(165,394),(190,384),(215,381),(238,383,1),(248,386),(265,398),(290,417),(315,443),(332,472),(342,505),(344,532),(340,565),(328,597),(313,630),(307,655),(311,674),(325,688),(346,702,1),
          (336,720),(316,740),(296,760,1),(295,772,1)]
def knight():
    s = P(curva(g(CUERPO))+"Z"); s = inter(union(s, stroked(s, 14)), rect(0, ARO+2, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(150, 470)
        return [minus(circle(x, y, 32*f), circle(x, y, 18.5)), circle(x, y, 7.5),
                drop(*q(94, 560), 9*f, *q(100, 548)),
                T([(182,449),(205,452),(226,444),(241,425),(244,403)], .6, 1, 1, 1, .6),                    # oreja
                T([(196,432),(212,430),(224,418)], .5, .9, .4),
                T([(232,474),(236,497),(231,521),(217,538),(206,544)], .5, 1, 1, .9, .8),                   # quijada
                T([(118,537),(138,512),(160,497),(184,489)], .5, 1, .9, .4),                                # pómulo
                T([(266,462),(272,515),(262,572),(241,628),(229,676),(234,712),(256,729),(287,724),(316,706)], .4, .9, 1, 1, 1, 1, .5),      # borde de la crin
                T([(299,505),(310,555),(296,612),(277,655),(267,690)], .4, 1, 1, 1, .4)]
    r = clara([s, union(campana(312, 196), aro(196))], lines(LW))
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(ARO+38, 118)))

# --- Las demás ---
def gota(y, h, r, c=18):
    """Remate en gota: base redonda en y, punta a la altura y+h; c la hace más llena."""
    return soft(sym(f"M499 {y}L510 {y}C{500+r*.8:.0f} {y} {500+r} {y+r*.35:.0f} {500+r} {y+r*.75:.0f}C{500+r} {y+r*1.4:.0f} {500+c} {y+h*.66:.0f} 510 {y+h}L499 {y+h}Z"), 3)
CORONA = soft(sym("M499 420L592 420C592 470 612 484 642 498C694 520 696 606 634 622L499 622Z"), 5)
CAPERUZA = soft(sym("M499 622L612 622C626 634 616 650 596 654C560 658 552 690 540 712L499 712Z"), 4)
COPA = soft(sym("M499 420L580 420C584 500 620 536 668 566C692 584 688 608 664 614C640 616 622 610 606 604L499 604Z"), 4)
TAZA = soft(sym("M499 400L568 400C578 448 640 484 640 552C640 578 636 594 626 606L499 606Z"), 3)
# Los dos gorros se ven del mismo tamaño: el blanco lleva un filete negro, mitad por fuera y mitad por dentro del contorno.
SOMBRERO = union(soft(sym("M499 588L612 588C640 592 642 634 606 648C560 666 528 678 520 714L520 740L499 740Z"), 4), oval(500, 752, 54, 34))
def alfil(gorro, color): return torneada([TAZA, gorro], 304, 190, (86, 352), collar=(158, 368), sombrero=color)
MOLDURA = soft(sym("M499 500L622 500C626 530 664 536 664 560L664 584L499 584Z"), 4)
BANDAS = (318, 416)
CABEZA = soft(minus(rect(330, 576, 670, 752), rect(470, 664, 530, 900)), 5)
def rey(g): return torneada([gota(*g), CORONA, CAPERUZA], 322, 214, (104, 376), collar=(184, 390), white=[minus(oval(500, 533, 82, 58), oval(500, 533, 61, 37))],
                  black=[minus(oval(500, 531, 80, 56), oval(500, 531, 62, 38))], rules=[(613, 96)])
def dama(g): return torneada([gota(*g), oval(500, 602, 112, 98), COPA], 322, 212, (102, 374), collar=(178, 388),
                   white=[line("M396 606C420 526 580 526 604 606", LW)], black=[line("M402 600C428 530 572 530 598 600", LB, True), line("M424 614L576 614", LB, True)])
def peon(c): return torneada([circle(*c)], 262, 176, (74, 380), collar=(146, 404))
# A igual silueta, lo blanco se ve más pequeño, porque el contorno le quita superficie: los remates de las blancas van algo mayores.
SET = {
 "king": rey((698, 140, 57, 34)), "queen": dama((684, 122, 53, 32)), "bishop": alfil(SOMBRERO, SOMBRERO), "knight": knight(),
 "rook": torneada([CABEZA], 316, 206, (118, 512), white=[line(f"M0 {y}L1000 {y}", LW) for y in BANDAS],
                  rules=[(574, 138), *zip(BANDAS, (100, 88))], moldura=MOLDURA),
 "pawn": peon((500, 556, 139)),
}
NEGRAS = {"king": rey((704, 130, 47)), "queen": dama((690, 112, 43)), "pawn": peon((500, 558, 126)),
          "bishop": alfil(union(SOMBRERO, stroked(SOMBRERO, 12)), inset(SOMBRERO, 8))}
for n, p in NEGRAS.items(): SET[n].update({k: p[k] for k in ("black", "open", "body")}, bsil=p["sil"])
PERFIL = {
 "king": (((40, 320), (196, 212), (376, 180), (440, 136), (600, 176)), ((0, 1), (620, 1), (720, 0))),
 "queen": (((40, 320), (196, 212), (370, 176), (436, 130), (600, 180)), ((0, 1), (560, 1), (640, 0))),
 "bishop": (((40, 300), (196, 190), (342, 156), (400, 116), (600, 140)), ((0, 1), (600, 1), (700, 0))),
 "knight": (((40, 310), (196, 196)), ((205, 1), (290, 0))),
 "rook": (((40, 314), (196, 206), (480, 130), (570, 166)), ((570, 1), (750, .4))),
 "pawn": (((40, 260), (196, 176), (360, 146)), ((420, 1), (470, 0))),
}
SET = perspectiva(SET, PERFIL)
