"""Relieve: piezas torneadas, redondas, con volumen en color. Tableros de pantalla."""
from geometria import *

W = 36
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def C(parts, **k): return compose(parts, w=W, gap=20, **k)
def foot(hw): return [pill(hw-52, 84, 170), pill(hw, 0, 112)]
def body(hw, neck, top): return sym(f"M499 120L{500+hw} 120C{500+hw-6} 270 {500+neck} 270 {500+neck} {top}L499 {top}Z")

SET = {
 "pawn": C([body(176, 74, 420), *foot(252), circle(500, 556, 136), pill(142, 376, 446)]),
 "rook": C([body(206, 142, 520), *foot(300),
            union(rect(262, 490, 738, 636, 44), *(rect(x, 560, x+124, 744, 30) for x in (262, 438, 614)))]),
 "bishop": C([body(200, 92, 390), *foot(300), sym("M499 400L596 400C706 480 706 610 499 742Z"), circle(500, 758, 52), pill(172, 356, 428)],
             cuts=[line("M520 500C566 540 610 590 640 680", 40)]),
 "knight": C([P("M452 750C700 750 800 540 744 130L560 130L420 640Z"),
              P("M292 130C290 236 340 286 404 346C440 380 452 410 452 452C420 420 372 412 336 402"
                "C312 366 288 322 240 318C186 314 150 356 162 412C174 462 214 492 230 540C240 580 262 616 290 644"
                "C274 690 272 740 292 790C340 776 366 744 378 706C384 748 402 786 440 812C474 776 484 734 474 690"
                "C620 630 680 440 646 130Z"), *foot(300)],
             cuts=[circle(336, 574, 32), line("M212 398L226 414", 30, True)]),
 "queen": C([body(204, 104, 390), *foot(300),
             union(sym("M499 400L604 400C640 510 750 540 806 640L499 690Z"),
                   *(circle(x, y, 68) for x, y in ((216, 630), (354, 668), (500, 682), (646, 668), (784, 630)))),
             pill(176, 354, 424)], solid=[circle(500, 786, 58)]),
 "king": C([body(204, 104, 390), *foot(300),
            sym("M499 400L604 400C650 460 790 470 790 580C790 660 640 676 499 616Z"), pill(176, 354, 424)],
           solid=[union(rect(450, 600, 550, 868, 26), rect(366, 700, 634, 796, 26))]),
}
