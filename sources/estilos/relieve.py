"""Relieve: piezas torneadas, redondas, con volumen en color. Tableros de pantalla."""
from geometria import *

W = 33                       # contorno de las blancas
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def slit(y): return line(f"M0 {y}L1000 {y}", 22)
def C(parts, **k): return compose(parts, w=W, gap=22, round=True, **k)
STEP = 192                   # altura del segundo escalón de la peana
IN = STEP - W
def foot(hw): return [pill(hw-48, 80, STEP), pill(hw, 0, 114)]
def body(hw, neck, top):
    return sym(f"M499 {IN}L{500+hw} {IN}L{500+hw} {STEP}C{500+hw-10} 300 {500+neck} 300 {500+neck} {top}L499 {top}Z")
FLOOR = slit(STEP + 11)

SET = {
 "pawn": C([body(196, 104, 430), *foot(280), circle(500, 588, 156)], solid=[pill(180, 398, 474)], bcuts=[FLOOR]),
 "rook": C([body(236, 172, 512 + W), *foot(334),
            union(rect(214, 512, 786, 660, 46), *(rect(x, 580, x+152, 768, 32) for x in (214, 424, 634)))], bcuts=[FLOOR]),
 "bishop": C([body(228, 128, 400), *foot(334), sym("M499 402L628 402C746 488 738 622 499 762Z")],
             solid=[pill(204, 364, 440)], fused=[circle(500, 774, 54)],
             cuts=[line("M524 506C578 550 630 610 676 730", 42)], bcuts=[FLOOR, slit(451)]),
 "knight": C([horse(f"M452 750C680 750 742 540 698 {IN}L560 {IN}L420 640Z"),
              horse(f"M256 {IN}L256 {STEP}C236 246 244 280 304 306C376 338 448 370 444 432C416 408 374 406 338 400"
                    f"C314 380 290 338 242 334C184 330 138 378 149 438C160 490 194 522 210 568C220 604 242 640 272 666"
                    f"C258 708 258 752 280 798C332 782 366 744 378 706C384 748 402 786 440 812C474 776 484 734 474 690"
                    f"C596 630 660 440 620 {IN}Z"), *foot(356)],
             cuts=[P("M260 572C268 610 314 634 356 618C358 580 310 550 260 572Z"), line("M184 430L202 450", 32, True)], bcuts=[FLOOR]),
 "queen": C([body(232, 140, 410), *foot(334),
             union(sym("M499 398L638 398C676 516 790 552 852 652L499 700Z"),
                   *(circle(x, y, 74) for x, y in ((170, 642), (332, 682), (500, 694), (668, 682), (830, 642))))],
            solid=[pill(212, 362, 436)], fused=[circle(500, 814, 56)], bcuts=[FLOOR]),
 "king": C([body(232, 140, 410), *foot(334),
            sym("M499 398L638 398C690 466 872 470 872 592C872 686 660 700 499 626Z")],
           solid=[pill(212, 362, 436)], bcuts=[FLOOR, slit(447)],
           fused=[union(rect(446, 616, 554, 870, 20), rect(360, 706, 640, 806, 28))]),
}
