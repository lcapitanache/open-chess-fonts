"""Corcel: juego de lujo de cabezas grandes, con rebordes torneados y un caballo de crin erizada."""
from geometria import *
from estilos.ebano import blanca, cross, LB, LW, rule, soft, W
from estilos.boj import trazo, oval
from estilos.adria import canto, final
from estilos.perspectiva import perspectiva

def gota(y, h, r, c=18):
    """Remate en gota: base redonda en y, punta a la altura y+h; c la hace más llena."""
    return soft(sym(f"M499 {y}L510 {y}C{500+r*.8:.0f} {y} {500+r} {y+r*.35:.0f} {500+r} {y+r*.75:.0f}C{500+r} {y+r*1.4:.0f} {500+c} {y+h*.66:.0f} 510 {y+h}L499 {y+h}Z"), 3)
T0 = 170                     # altura de la basa
def basa(hw, a):
    """Peana y, sobre ella, un toro que se recoge en un reborde de semiancho a."""
    c = 500+hw-22
    return [union(sym(f"M499 50L{c-20} 50C{c+6} 62 {c+6} 98 {c-22} 108C{c-50} 118 {500+a+6} 120 {500+a-8} 140L499 140Z"), canto(a, 122, T0+4)), soft(rect(500-hw, 0, 500+hw, 62), 16)]
def fuste(a, b, y): return sym(f"M499 {T0+4-W}L{500+a} {T0+4-W}L{500+a} {T0}C{500+b+(a-b)*.4:.0f} {T0+(y-T0)*.25:.0f} {500+b} {T0+(y-T0)*.55:.0f} {500+b} {y}L499 {y}Z")
def pieza(partes, hw, a, st, collar, white=(), black=(), rules=(), top=(), neto=True, holgado=False):
    """st: semianchos del fuste y su altura; collar: semiancho y alturas. Basa, fuste y collar se separan con una línea."""
    b, peana = basa(hw, a)
    r = blanca([peana, inter(b, rect(0, 56, 1000, 900)), fuste(*st), canto(*collar), *partes, *top], white, roce=(W+2, 24 if holgado else 20.4), neto=neto)
    return final(r, union(*black, *(rule(*z) for z in rules), rule(collar[2]-14, collar[0]*.44), rule(collar[1]+4, st[1]-16), rule(T0+4, st[0]-35), rule(59, hw-64)))

# --- Caballo: calcado de la foto, en sus coordenadas (y hacia abajo) ---
SX, SY = 1.95, 1.72
def q(x, y, *e): return (500+(x-238)*SX, T0-6+(645-y)*SY, *e)
def g(ps): return [q(*p) for p in ps]
CARA = [(170,656,1),(158,637),(145,617),(140,598),(143,578),(152,566),(170,554),(190,544),(201,533),(210,515),(214,495),(213,478),(207,467),(198,462),(185,463),(175,467),(160,478),(145,493),(137,502),(135,512),
        (142,526,1),(139,531,1),(125,531),(117,537),(111,547,1),(97,536,1),(108,523),(115,508),(117,495),(111,487),(104,493),(99,508),(93,528,1),(77,536,1),(77,519,1),(66,508),(60,496),(63,486),(72,466),(83,443),(93,415),(103,396,1),
        (91,386),(83,370),(81,346,1),(92,357),(104,360,1)]
# Crin: punta de cada mechón y la muesca que le sigue
CRIN = [((110,311),(124,324)), ((138,285),(150,301)), ((172,266),(183,287)), ((209,260),(214,283)), ((245,259),(246,283)), ((281,266),(278,292)), ((319,288),(307,312)), ((347,317),(332,336)), ((371,346),(351,363)),
        ((390,384),(367,399)), ((399,427),(375,436)), ((402,469),(377,476)), ((399,510),(372,514)), ((393,553),(368,553)), ((386,595),None)]
def crin():
    o = []; u = (104,360)
    for p, m in CRIN:
        o += [((u[0]+p[0])/2+(p[1]-u[1])*-.06, (u[1]+p[1])/2+(p[0]-u[0])*.06), (*p, 1)]
        if m: o += [((p[0]+m[0])/2+(m[1]-p[1])*-.02, (p[1]+m[1])/2), (*m, 1)]; u = m
    return o + [(370,587),(350,585,1),(347,612),(338,656,1)]
CORTES = [((214,283),(196,310)), ((246,283),(224,308)), ((278,292),(252,314)), ((307,312),(280,328)), ((332,336),(304,348)), ((351,363),(324,374)), ((367,399),(338,402)), ((375,436),(345,430)),
          ((377,476),(347,462)), ((372,514),(347,494)), ((368,553),(347,528))]
def knight():
    s = P(curva(g(CARA+crin()))+"Z"); s = inter(union(s, stroked(s, 12)), rect(0, T0-20, 1000, 900))
    def lines(w):
        neg = w != LW; f = .92 if neg else 1
        T = lambda ps, *ws: trazo(puntos(g(ps)), [w*k for k in ws])
        x, y = q(131, 403); e, z = (.2, .95) if neg else (0, 1)      # z: con otros valores skia falla al rellenar la negra
        return [minus(circle(x, y, 29*f), circle(x, y, 16)), circle(x, y, 7),
                drop(*q(74, 497), 9*f, *q(80, 490)) if neg else drop(*q(87, 480), 7.5, *q(93, 471)),
                T([(109,388),(128,381),(150,386)], .5, 1, .5),                                                   # ceja
                T([(150,416),(130,442),(110,468)], .4, .9, .4),                                                  # testuz
                T([(150,362),(160,338),(168,304),(178,324),(179,346),(170,362),(156,368)], .8, .9, .7, .9, .9, .8, .6),   # oreja
                T([(199,362),(220,386),(231,415),(227,442),(210,458) if neg else (204,463)], .4, 1, 1, 1),      # carrillo
                T([(186,321),(215,312),(250,317),(280,331),(305,352),(325,380),(336,412),(341,450),(342,500),(342,545),(345,574) if neg else (350,585)], .5, 1, 1, 1, 1, 1, 1),   # nacimiento de la crin
                T([(222,352),(252,370),(273,398),(284,438),(284,500),(282,548)], .4, 1, 1, 1, .4),
                T([(246,420),(250,452),(244,496),(241,530)], .4, .8, .4),
                T([(208,548),(232,548),(262,559),(288,582),(302,612)], .4, 1, 1, .4),                           # pecho
                *(T([(m[0]+(c[0]-m[0])*k, m[1]+(c[1]-m[1])*k) for k in (e, z)], .9, .5) for m, c in CORTES)]
    b, peana = basa(312, 226)
    r = blanca([peana, inter(b, rect(0, 56, 1000, 900)), s], lines(LW))
    r["white"] = minus(union(r["white"], circle(424, 737, 5)), drop(*q(126, 513), 8, *q(116, 531)))     # la mandíbula es más estrecha que dos contornos: se abre por dentro
    return final(r, union(inter(union(*lines(LB)), inset(r["sil"], 13)), rule(T0+2, 145), rule(59, 250)))

# --- Las demás ---
_g, _gl = agranda(300, 300, 1.1, 1.08)               # cabezas ampliadas a la medida de Ébano
CAPULLO = _g(agranda(600, 600, 1, .912)[0](union(soft(sym("M499 282L596 282C676 292 716 350 720 430L716 474C706 552 644 594 572 598L499 598Z"), 4), canto(272, 398, 474))))      # del rey
def cruz(*c): return move(cross(*c), d=.9, y=36)
COPA = _g(agranda(582, 582, 1, .907)[0](soft(sym("M499 282L596 282C676 292 704 350 700 424C698 470 740 512 812 540C780 572 744 574 712 548C694 582 652 588 628 552C606 584 570 580 552 548C538 568 520 574 499 574Z"), 4)))
CUPULA = oval(500, 578, 174, 114)
ONDA = [(712,548,1),(694,574),(654,578),(628,552,1),(604,577),(572,574),(552,548,1),(534,568),(500,574),(466,568),(448,548,1),(428,574),(396,577),(372,552,1),(346,578),(306,574),(288,548,1)]
MITRA = agranda(704, 704, 1, .934)[0](union(minus(soft(sym("M499 282L580 282C650 290 680 336 682 392C684 510 624 612 544 704L499 704Z"), 4), P("M352 700L404 716L496 520L448 498Z")), canto(222, 364, 430)))
def boton(k): return union(soft(sym(f"M499 364L570 364C{630+k} 372 {656+k} 414 {660+k} 466C{658+k} {582+k} {600+k*.75:.0f} {652+k} 536 {680+k}C518 {690+k} 508 {702+k} 500 {720+k}L499 {720+k}Z"), 3), canto(200+k*.75, 438, 502))
ALMENAS = union(rect(374, 676, 424, 900), rect(576, 676, 626, 900))
CABEZA = union(soft(minus(rect(236, 548, 764, 770), ALMENAS), 6), soft(sym("M499 470L662 470C706 484 726 520 728 566L499 566Z"), 4))
def rey(c): return pieza([c, CAPULLO], 326, 232, (140, 72, 287), (204, 262, 340), white=[line("M272 463L728 463", W, True)], rules=[(463, 258)])
def dama(*g): return pieza([CUPULA, COPA], top=[gota(*g)], hw=326, a=232, st=(140, 72, 287), collar=(204, 262, 340), black=[_gl(curva([(x, y, *e) for x, y, *e in ONDA if 370 < x < 630]), LB, True)])
def peon(k): return pieza([boton(k)], 264, 184, (108, 54, 341), (158, 316, 394), rules=[(504, 136)])
# Lo macizo se ve más grande que lo hueco: la cruz, los remates y la cabeza del peón van algo menores en las negras.
SET = {
 "king": rey(cruz(45, 120, 62, 70)),
 "queen": dama(662, 162, 70, 38),
 "knight": knight(),
 "rook": pieza([CABEZA], 322, 228, (156, 122, 436), (220, 416, 499), rules=[(548, 190), (485, 154)], white=[line("M0 548L1000 548", W)], holgado=True),
 "pawn": peon(10),
}
SET["pawn"]["white"] = union(SET["pawn"]["white"], inter(SET["pawn"]["sil"], line("M334 503L666 503", W)))
NEGRAS = {"king": rey(cruz(33, 110, 53, 58)), "queen": dama(664, 152, 60, 30), "pawn": peon(0)}
for n, p in NEGRAS.items(): SET[n].update({k: p[k] for k in ("black", "open", "body")}, bsil=p["sil"])
PERFIL = {
 "king": (((60, 326), (150, 236), (283, 212), (456, 298)), ((0, 1), (492, 1), (592, 0))),
 "queen": (((60, 326), (150, 236), (283, 212), (420, 220)), ((0, 1), (300, 1), (440, 0))),
 "knight": (((60, 312), (150, 226)), ((178, 1), (270, 0))),
 "rook": (((60, 322), (150, 230), (460, 210), (560, 262)), ((560, 1), (770, .35))),
 "pawn": (((60, 264), (150, 186), (353, 158), (470, 206)), ((0, 1), (520, 1), (600, 0))),
}
SET = perspectiva(SET, PERFIL)

# --- Alfil, con sus listones ---
from estilos.listones import alfil, espejo, liston
# Listones largos que se afilan como los mechones de la crin.
_l = trazo([(478, 120), (560, 60), (670, 46), (770, 78), (858, 80), (924, 46)], [84, 84, 84, 84, 74, 50])
_f = (((112, 160), (190, 90), (280, 190), (430, 222)), ((0, 1), (460, 1), (550, 0)))
def _a(*g): return alfil([canto(190, 262, 340), MITRA, gota(*g)], [espejo(_l), _l], _f, a=84, y=279, roce=(31, 18), white=[line("M322 449L678 449", W)], rules=[(450, 148), (326, 104), (256, 54)])
SET["bishop"] = _a(672, 132, 60, 38); _b = _a(674, 122, 50, 30)
SET["bishop"].update({k: _b[k] for k in ("black", "open", "body")}, bsil=_b["sil"])
