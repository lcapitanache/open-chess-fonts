"""Brida: juego de lujo de bases anilladas, con un caballo embridado de crin en llamas y un rey de remate labrado."""
from geometria import *
from estilos.ebano import blanca, LB, LW, rule, bajo, soft, W
from estilos.boj import trazo, oval
from estilos.adria import canto, final
from estilos.perspectiva import perspectiva

T0 = 184                     # altura de la base: peana, toro y anillo
def base(hw, a): return [soft(rect(500-hw, 0, 500+hw, 76), 14), canto(hw-10, 47, 134), canto(a, 105, T0)]
def fuste(a, b, y): return sym(f"M499 {T0-W}L{500+a} {T0-W}C{500+b+(a-b)*.45:.0f} {T0+(y-T0)*.12:.0f} {500+b} {T0+(y-T0)*.5:.0f} {500+b} {y}L499 {y}Z")
def pieza(partes, hw, a, st, white=(), black=(), rules=(), cuts=()):
    """st: semianchos del fuste y su altura."""
    r = blanca([*base(hw, a), fuste(*st), *partes], white, cuts, roce=(18, 18), neto=True, suelo=0)
    return final(r, union(*black, *(rule(*z) for z in rules), rule(T0-14, st[0]-34), rule(120, a-44), rule(62, hw-62)))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 2.14, 1.94
def q(x, y, *e): return (500+(x-167)*SX, T0-6+(545-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CARA = [(92,552,1),(82,534),(77,512),(79,494),(87,478),(99,465),(110,456),(117,446,1),(108,438),(100,430,1),(99,440),(92,448),(84,447),(73,454,1),(69,441),(77,428),(80,416,1),(74,412),(68,417),(66,428),(62,441),(50,447,1),
        (46,431),(39,424),(37,412),(40,400),(46,392,1),(47,382),(55,360),(64,338),(70,318),(73,304),(71,292),(60,282),(53,268),(56,254),(62,244,1),(74,257),(84,267,1),(91,257),(99,247),(112,243),(120,247,1)]
CRIN = [((158,240),(140,262)), ((202,249),(182,273)), ((238,265),(212,289)), ((272,295),(239,311)), ((293,334),(256,341)), ((298,379),(262,371)), ((292,418),(259,406)), ((279,456),(249,441)), ((275,489),(248,490))]
def crin():
    o = []; u = (120,247)
    for p, m in CRIN:
        dx, dy = p[0]-u[0], p[1]-u[1]
        o += [((u[0]+p[0])/2+dy*.2, (u[1]+p[1])/2-dx*.2), (*p, 1), ((p[0]+m[0])/2-(m[1]-p[1])*.06, (p[1]+m[1])/2), (*m, 1)]; u = m
    return o + [(276,508),(308,508,1),(303,525),(286,536),(262,538),(242,541,1),(236,557,1)]
HUECO = [(129,381),(141,378),(150,390),(149,406),(142,421),(129,430),(119,421),(115,408),(120,393)]
def knight():
    s = P(curva(g(CARA+crin()))+"Z"); s = union(s, stroked(s, 10));
    s = minus(s, P(curva([*g(HUECO), q(*HUECO[0])])+"Z"))
    s = inter(s, rect(0, T0-W, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(133, 307); e = 1 if neg else 0
        return [minus(circle(x, y, 29*f), circle(x, y, 15)), circle(x, y, 6.5),                                 # hebilla
                circle(*q(88, 331), 11*f), T([(72+4*e,322),(88,315),(108,318)], .6, 1, .5),                     # ojo y ceja
                drop(*q(53, 411), 8*f, *q(57, 403)),
                T([(112,250+6*e),(119,268),(118,290),(107,305),(91,302)], .8, 1, 1, .9, .5),                    # oreja
                T([(133,294),(134,278),(135,262+9*e)], 1, 1, 1),                                                # frontalera
                T([(127,319),(112,350),(94,400)], 1, 1, 1),                                                     # carrillera
                T([(46+5*e,388),(68,397),(93,404),(118,424),(160,462),(205,500),(250-13*e,540-12*e)], 1, 1, 1, 1, 1, 1, 1),   # muserola y rienda
                T([(108+10*e,441+10*e),(150,481),(195-8*e,520-7*e),(222-16*e,543-13*e)], 1, 1, 1, 1),
                T([(163,302),(175,324),(177,342),(170,358),(154,363),(136,361)], .5, 1, 1, 1, .9, .5),          # carrillo
                T([(165,278) if neg else (145,267),(184.0,285),(213.2,304.8),(234,336.6),(243,370),(242,405),(235.0,440),(229,475),(232,505-3*e),(240-5*e,522-9*e)], .5, 1, 1, 1, 1, 1, 1, 1, 1, .8),   # nacimiento de la crin
                T([(176,298),(198,324),(206,355),(202.0,395),(188,430),(176,452)], .4, 1, 1, 1, .8, .4)]          # cuello
    r = blanca([*base(292, 212), s], lines(LW), roce=(18, 18), neto=True, suelo=0)
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0-14, 124), rule(120, 164), rule(62, 230)))

# --- Las demás ---
DISCO = canto(208, 288, 371)
COLLAR = [(293, 50), (357, 96)]
CUENCO = soft(sym("M499 342L612 342C626 404 676 448 730 500C784 552 806 604 762 630C716 654 640 661 560 661L499 661Z"), 5)
HOJA = sym("M499 632L537 632C538 676 542 708 558 738C572 764 574 786 560 816C546 846 522 866 503 898L499 898Z")
REMATE = soft(union(HOJA, circle(382, 772, 51), circle(618, 772, 51), rect(420, 756, 580, 788)), 8)     # hoja con una bola a cada lado
CUERPO = soft(sym("M499 342L622 342C612 420 634 490 722 556L722 604L499 604Z"), 4)
CUPULA = oval(500, 622, 190, 92)
PETALOS = soft(union(*(oval(x, y, 86, 55) for x, y in ((500, 578), (390, 582), (610, 582), (280, 602), (720, 602)))), 3)
def aguja(y, r, h): return union(circle(500, y, r), soft(sym(f"M499 {y}L{500+r*.72:.0f} {y+r*.62:.0f}L510 {y+h}L499 {y+h}Z"), 3))
ALMENAS = union(rect(366, 684, 418, 900), rect(582, 684, 634, 900))
COPA = soft(minus(sym("M499 471L640 471C716 484 764 540 764 610L764 770L499 770Z"), ALMENAS), 6)
_h = soft(HOJA, 8); BORDES = [minus(inset(_h, 4), inset(_h, W)), *(minus(circle(x, 772, 47), circle(x, 772, 22)) for x in (382, 618))]     # cada una con su contorno entero
REY = pieza([DISCO, CUENCO, REMATE], 326, 224, (140, 70, 312), white=BORDES, rules=COLLAR)
_p = inset(PETALOS, 6)
FILO = soft(inter(minus(_p, inset(_p, LB)), inter(inset(union(CUERPO, CUPULA), 14), rect(346, 400, 654, 800))), 8)                                        # borde de los pétalos en la negra
def dama(*a): return pieza([DISCO, CUPULA, CUERPO, PETALOS, aguja(*a)], 326, 224, (140, 70, 312), rules=COLLAR, black=[FILO])
SET = {
 "king": REY,
 "queen": dama(740, 54, 122),
 "knight": knight(),
 "rook": pieza([canto(222, 420, 500), COPA], 322, 220, (160, 124, 440), rules=[(424, 92), (486, 120)]),
 "pawn": pieza([canto(172, 362, 444), circle(500, 551, 136)], 264, 172, (108, 54, 382), black=[bajo(551, 136, 62)], rules=[(366, 36)]),
}
PERFIL = {
 "king": (((62, 326), (120, 224), (170, 140), (330, 208), (357, 130)), ((0, 1), (371, 1), (460, 0))),
 "queen": (((62, 326), (120, 224), (170, 140), (330, 208), (357, 130)), ((0, 1), (371, 1), (460, 0))),
 "knight": (((62, 292), (120, 212)), ((184, 1), (280, 0))),
 "rook": (((62, 322), (120, 220), (170, 160), (460, 200), (560, 262)), ((560, 1), (770, .35))),
 "pawn": (((62, 264), (120, 172), (170, 110), (380, 160)), ((0, 1), (900, 1)), (551, 136)),
}
SET = perspectiva(SET, PERFIL)

# --- Alfil, con sus listones ---
from estilos.listones import alfil, espejo, liston
# Listones caídos que acaban en bola, como el remate del rey.
_l = liston([(478, 120, 1), (566, 52), (680, 66), (776, 92), (836, 60)]); _l = union(_l, circle(838, 62, 54))
BULBO = soft(sym("M499 311L580 311C664 326 716 376 716 436C712 520 580 560 539 690L499 690Z"), 4)
TAJO = P("M322 566L364 600L474 446L448 428Z")
SET["bishop"] = alfil([canto(176, 208, 290), canto(150, 261, 340), soft(minus(BULBO, TAJO), 6), circle(500, 726, 58)], [espejo(_l), _l],
                      (((112, 160), (190, 108), (258, 176), (325, 120)), ((0, 1), (345, 1), (440, 0))), a=100, y=226, rules=[(199, 72), (275, 108), (326, 86)])
