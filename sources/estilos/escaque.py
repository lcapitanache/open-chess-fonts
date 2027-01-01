"""Escaque: geométrica, con el rombo como motivo. Uso general e interfaces."""
from geometria import *

W = 33                       # contorno de las blancas
TOP0 = 132                   # altura de la peana
IN = TOP0 - W                # los cuerpos bajan hasta aquí para compartir el trazo con la peana

def rhomb(x, y, r):
    """El escaque girado: motivo que comparten las piezas."""
    return P(f"M{x-r} {y}L{x} {y-r}L{x+r} {y}L{x} {y+r}Z")
def base(hw): return rect(500-hw, 0, 500+hw, TOP0, 34)
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def flare(hw, neck, top):
    """Cuerpo acampanado: de la peana (semiancho hw) al cuello."""
    return sym(f"M499 {IN}L{500+hw} {IN}L{500+hw} 130C{500+hw} 256 {500+neck} 286 {500+neck} {top}L499 {top}Z")
def slit(y, w=34): return line(f"M0 {y}L1000 {y}", w)
def C(parts, **k): return compose(parts, w=W, gap=0, **k)

FLOOR = slit(149)            # hueco sobre la peana, que conserva sus esquinas
BAND = line("M0 270L1000 270", 33)

SET = {
 "pawn": C([flare(206, 108, 400), base(262), circle(500, 556, 152)],
           solid=[pill(172, 352, 424)], bcuts=[FLOOR, slit(438, 28)]),
 "rook": C([flare(250, 172, 490 + W), base(312),
            P("M218 490L782 490L782 748L642 748L642 652L570 652L570 748L430 748L430 652L358 652L358 748L218 748Z")],
           cuts=[rhomb(500, 318, 66)], bcuts=[FLOOR, slit(533)]),
 "bishop": C([flare(236, 130, 300), base(312),
              P("M500 756C392 684 282 590 282 474C282 396 330 346 388 296L612 296C670 346 718 396 718 474C718 590 608 684 500 756Z")],
             solid=[pill(200, 264, 334), rhomb(500, 778, 62)],
             cuts=[line("M504 470L780 746", 40)], bcuts=[FLOOR, slit(348, 28)]),
 "knight": C([horse(f"M250 {IN}L250 130C238 208 244 260 302 292C366 326 432 362 434 428C412 394 384 376 348 372C322 370 302 366 280 354L240 336C222 324 202 324 186 336L158 358C142 372 138 390 143 410L156 506"
                    f"C159 522 166 534 176 546L268 660C284 680 290 690 290 716L290 800C338 780 362 758 380 728L414 812C450 790 472 754 482 712"
                    f"C640 690 736 520 726 120L726 {IN}Z"), base(345)], round=True,
             cuts=[line("M486 606C626 552 708 416 702 150", 33), rhomb(338, 574, 44), rhomb(206, 452, 22)], bcuts=[FLOOR]),
 "queen": C([sym(f"M499 {IN}L752 {IN}L752 130L764 262L880 616L692 452L656 712L499 516Z"), base(312)],
            wcuts=[BAND], cuts=[rhomb(500, 372, 48)], bcuts=[FLOOR, BAND],
            fused=[rhomb(x, y, 62) for x, y in ((122, 618), (346, 716), (654, 716), (878, 618))]),
 "king": C([sym(f"M499 {IN}L752 {IN}L752 130L764 262C872 338 920 430 872 516C812 610 630 602 499 512Z"), base(312)],
           wcuts=[BAND], cuts=[rhomb(500, 390, 50)], bcuts=[FLOOR, BAND],
           fused=[rect(450, 512, 550, 816), rect(366, 644, 634, 740)]),
}
