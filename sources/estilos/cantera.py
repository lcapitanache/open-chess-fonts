"""Cantera: solo líneas rectas, facetas de piedra tallada. Títulos, carteles y logotipos."""
from geometria import *

W = 33                       # contorno de las blancas
TOP0 = 126                   # altura de la peana
IN = TOP0 - W
def slit(y): return line(f"M0 {y}L1000 {y}", 22)
def C(parts, **k):
    k.setdefault("shade", rect(500, -10, 1000, 900)); return compose(parts, w=W, gap=22, **k)
def foot(hw=334): return sym(f"M499 0L{500+hw} 0L{500+hw-48} {TOP0}L499 {TOP0}Z")
def cone(hw, neck, top): return sym(f"M499 {IN}L{500+hw} {IN}L{500+neck} {top}L499 {top}Z")
def ridge(white, dark, *extra):
    """Arista central: completa en las blancas; en las negras se detiene antes de partir la punta."""
    return dict(wcuts=[line(f"M500 0L500 {white}", 24)], bcuts=[line(f"M500 0L500 {dark}", 22), FLOOR, *extra])

FLOOR, RIM = slit(TOP0 + 11), slit(287)
CROWN = 276 - W
band = sym(f"M499 {IN}L720 {IN}L698 276L499 276Z")

SET = {
 "pawn": C([cone(204, 96, 440), foot(284), sym("M499 446L600 446L678 592L600 742L499 742Z")],
           solid=[sym("M499 398L692 398L640 478L499 478Z")], **ridge(742, 660)),
 "rook": C([cone(236, 160, 500 + W), foot(), sym("M499 500L686 500L782 590L782 764L650 764L650 674L570 674L570 764L499 764Z")],
           **ridge(764, 630)),
 "bishop": C([cone(226, 98, 370), foot(), sym("M499 366L618 366L750 528L499 820Z")],
             solid=[sym("M499 326L702 326L648 400L499 400Z")],
             cuts=[inter(line("M470 470L800 800", 44), rect(500, 0, 1000, 900))], **ridge(806, 650)),
 "knight": C([P(f"M298 {IN}L274 186L332 248L428 314L468 408L396 366L308 296L282 224L190 206L110 272L104 350L232 566L286 676L270 820L398 708L446 828L536 714"
                f"L722 622L820 420L812 {IN}Z"), foot(370)],
             cuts=[P("M288 556L416 612L370 526Z"), P("M150 326L206 378L199 320Z"),
                   stroked(P("M446 880L478 640L640 470L566 -20L565 -20L639 470L477 640L445 880Z"), 22)],
             bcuts=[FLOOR],
             shade=P("M446 880L478 640L640 470L566 -20L900 -20L900 880Z")),
 "queen": C([sym(f"M499 {CROWN}L698 {CROWN}L698 276L900 664L712 520L688 772L580 530L499 826Z"), band, foot()], **ridge(800, 580, RIM)),
 "king": C([sym(f"M499 {CROWN}L698 {CROWN}L698 276L884 488L776 636L596 636L499 548Z"), band, foot()],
           fused=[P("M500 516L550 570L550 672L640 650L640 780L550 758L566 852L434 852L450 758L360 780L360 650L450 672L450 570Z")],
           **ridge(524, 450, RIM)),
}
