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
BEAD = 74                    # remate del alfil y puntas de la dama
BAND = line("M0 270L1000 270", 33)

SET = {
 "pawn": C([flare(206, 108, 400), base(262), circle(500, 556, 152)],
           solid=[pill(172, 352, 424)], bcuts=[FLOOR, slit(438, 28)]),
 "rook": C([flare(250, 172, 490 + W), base(312),
            P("M218 490L782 490L782 748L642 748L642 652L570 652L570 748L430 748L430 652L358 652L358 748L218 748Z")],
           cuts=[rhomb(500, 318, 66)], bcuts=[FLOOR, slit(533)]),
 "bishop": C([sym(f"M499 {IN}L736 {IN}L736 130C736 214 580 204 580 300L499 300Z"), base(312),
              P("M500 730C396 662 282 574 282 462C282 384 350 342 420 296L580 296C650 342 718 384 718 462C718 574 604 662 500 730Z")],
             solid=[pill(160, 272, 338)], fused=[rhomb(500, 760, BEAD)],
             cuts=[line("M504 454L780 730", 40)], bcuts=[FLOOR, slit(348, 28)]),
 "knight": C([P(f"M306 {IN}L306 130C278 206 330 238 392 284C436 317 470 356 466 410C448 386 426 372 402 358C354 336 318 312 296 270L280 230L186 218L122 270"
                f"C104 292 98 322 102 352C106 386 116 408 132 434L250 612C264 632 274 648 274 672L278 810C332 788 374 756 400 712L450 818"
                f"C494 790 520 752 530 704C754 684 838 504 822 130L822 {IN}Z"), base(345)], round=True,
             cuts=[line("M578 628C702 574 756 410 736 158", 33), rhomb(362, 566, 54), rhomb(186, 344, 30)], bcuts=[FLOOR]),
 "queen": C([sym(f"M499 {IN}L752 {IN}L752 130L764 262L880 616L692 452L656 712L499 516Z"), base(312)],
            wcuts=[BAND], cuts=[rhomb(500, 372, 48)], bcuts=[FLOOR, BAND],
            fused=[rhomb(x, y, BEAD) for x, y in ((122, 618), (346, 716), (654, 716), (878, 618))]),
 "king": C([sym(f"M499 {IN}L752 {IN}L752 130L764 262C872 338 920 430 872 516C812 610 630 602 499 512Z"), base(312)],
           wcuts=[BAND], cuts=[rhomb(500, 390, 50)], bcuts=[FLOOR, BAND],
           fused=[rect(450, 512, 550, 816), rect(366, 644, 634, 740)]),
}
