"""Relieve: piezas torneadas, redondas, con volumen en color. Tableros de pantalla."""
import math
import pathops
from geometria import *
from estilos.boj import trazo

W = 33                       # contorno de las blancas
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def slit(y): return line(f"M0 {y}L1000 {y}", 22)
def C(parts, **k): return compose(parts, w=W, gap=22, round=True, **k)
STEP = 192                   # altura del segundo escalón de la peana
IN = STEP - W
def foot(hw): return [pill(hw-48, 80, STEP), pill(hw, 0, 114)]
def body(hw, neck, top):
    return sym(f"M499 {IN}L{500+hw} {IN}L{500+hw} {STEP}C{500+hw-10} 300 {500+neck} 300 {500+neck} {top}L499 {top}Z")
BEAD = 66                    # bolita del alfil y de la dama
FLOOR = slit(STEP + 11)

# --- Caballo: calcado de la foto de una pieza de mármol, en sus coordenadas (y hacia abajo) -----------------------
def q(x, y, *esquina): return (498+(x-890)*1.34, STEP+4+(584-y)*1.12, *esquina)
def g(*ps): return [q(*p) for p in ps]
FRENTE = [(757,620,1), (757,582), (735,562), (718,542), (722,516), (738,484), (766,448), (814,400), (848,353), (868,325),
          (876,310,1)]
CARA = [(876,310,1), (852,305), (828,310), (800,322), (775,338), (758,350,1), (757,362), (750,375), (735,379),
        (716,385), (704,378), (699,367,1), (686,374), (668,369), (656,362), (651,338), (645,308), (652,284),
        (670,268), (692,246), (716,217), (738,190), (749,168), (764,154), (783,146,1), (788,128), (798,107),
        (812,91), (820,87,1), (801,52), (803,6,1), (838,26), (862,66,1), (860,28), (882,-10,1), (916,26),
        (930,76,1)]
CRIN = [(930,76,1), (950,79), (996,95), (1040,126), (1078,167), (1106,210), (1125,260), (1135,320), (1132,370),
        (1121,435), (1106,500), (1094,565,1), (1050,570), (1012,581,1), (1012,620,1)]
RAYAS = [((981,97), (983,116), (982,134)), ((1017,108), (1018,134), (1014,160)), ((1078,168), (1066,192), (1052,215)),
         ((1106,218), (1088,242), (1070,264)), ((1126,278), (1101,298), (1076,317)), ((1134,348), (1106,367),
         (1078,384)), ((1120,432), (1093,448), (1062,457)), ((1102,500), (1076,513), (1046,519))]
OJO = [(776, 208, 1), (786, 184), (808, 167), (844, 158, 1), (836, 182), (814, 202), (776, 208, 1)]
MEJILLA = [(912, 297), (938, 281), (958, 254), (965, 214)]
CUELLO = [(916, 348), (896, 396), (858, 456), (808, 518)], [(976, 160), (1003, 218), (1018, 278), (1019, 340)]
HUSO = [.62+.5*math.sin(math.pi*i/16) for i in range(17)]    # grueso al centro, fino en las puntas

def caballo(w=24):
    s = P(curva(g(*FRENTE, *CARA[1:], *CRIN[1:])) + "Z")
    s = inter(union(s, stroked(s, 16, join=pathops.LineJoin.ROUND_JOIN)), rect(0, IN, 1000, 1000))
    def lineas(negra):
        T = lambda ps, *ws: trazo(puntos(g(*ps)), [w*z for z in ws])
        def raya(r):
            (x, y), m, (X, Y) = r; h = lambda t: (x+(X-x)*t, y+(Y-y)*t)
            return trazo(g(h(.4), h(1.12)), [w*1.05, w*.72]) if negra else trazo(g(h(.1), m, (X, Y)), [w*1.1, w, w*.7])
        o = P(curva(g(*OJO)) + "Z")
        for x in (*(T(c, *HUSO) for c in CUELLO), trazo(g((684, 320), (692, 304)), [36, 36]),
                  T([(710, 358), (718, 350), (727, 343), (745, 335)], .9, .9, .8) if negra else
                  T([(702, 364), (712, 352), (726, 341), (742, 333)], 1.2, .9, .7),
                  # en la blanca, la mejilla nace dentro del contorno de la quijada, con su mismo grosor
                  T([(888, 302), *MEJILLA], 1, 1, .95, .7) if negra else
                  trazo(puntos(g((824, 304), (852, 298), (880, 301), *MEJILLA)), [31, 32, 32, 29, 25, 21, 17]),
                  *map(raya, RAYAS)):
            o = union(o, inter(x, inset(s, 5)))
        return o
    r = C([s, *foot(334)], wcuts=[lineas(False)], bcuts=[FLOOR])
    blancos = inter(inter(lineas(True), inset(r["sil"], 16)), rect(0, STEP+4, 1000, 1000))
    return dict(r, **{k: minus(r[k], blancos) for k in ("black", "open", "body")})

SET = {
 "pawn": C([body(196, 104, 430), *foot(280), circle(500, 588, 156)], solid=[pill(180, 398, 474)], bcuts=[FLOOR]),
 "rook": C([body(236, 172, 512 + W), *foot(334),
            union(rect(214, 512, 786, 660, 46), *(rect(x, 580, x+152, 768, 32) for x in (214, 424, 634)))], bcuts=[FLOOR]),
 "bishop": C([body(228, 102, 400), *foot(334), sym("M499 402L612 402C746 484 738 608 499 736Z")],
             solid=[pill(186, 364, 440)], fused=[circle(500, 770, BEAD)],
             cuts=[line("M524 500C578 542 630 600 676 716", 42)], bcuts=[FLOOR, slit(451)]),
 "knight": caballo(),
 "queen": C([body(232, 140, 410), *foot(334),
             union(sym("M499 398L638 398C676 516 790 552 852 652L499 700Z"),
                   *(circle(x, y, 74) for x, y in ((170, 642), (332, 682), (500, 694), (668, 682), (830, 642))))],
            solid=[pill(212, 362, 436)], fused=[circle(500, 804, BEAD)], bcuts=[FLOOR]),
 "king": C([body(232, 140, 410), *foot(334),
            sym("M499 398L638 398C690 466 872 470 872 592C872 686 660 700 499 626Z")],
           solid=[pill(212, 362, 436)], bcuts=[FLOOR, slit(447)],
           fused=[union(rect(446, 616, 554, 870, 20), rect(360, 706, 640, 806, 28))]),
}
