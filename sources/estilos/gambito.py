"""Piezas clásicas de libro, con curvas de torno y detalle de grabado. No se publican como fuente: son las de la ficha Moneda."""
from geometria import *

W = 33                       # contorno de las blancas
TOP0 = 152                   # altura de la peana
FOOT = TOP0 - W              # las partes apoyadas bajan un trazo para compartir la línea de unión
def plinth(hw=334, top=214):
    b, t = 500+hw, 500+top
    return sym(f"M499 0L{b-28} 0C{b+4} 0 {b+4} 66 {b-28} 74C{(b+t)/2} 90 {t+12} 112 {t} {TOP0}L499 {TOP0}Z")
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def slit(y): return line(f"M0 {y}L1000 {y}", 24)
def crest(*c, base=TOP0):
    """Línea de la crin en dos tramos, abierta en el centro del cuello."""
    return taper(c, 0, .44, 32, 20), inter(taper(c[::-1], 0, .32, 36, 20), rect(0, base, 1000, 1000))
def C(parts, **k): return compose(parts, w=W, gap=24, **k)

FLOOR, RIM = slit(TOP0 + 12), slit(300)      # huecos rectos en las negras
RING = line("M200 596L800 596", 26)
BEAD = 62                    # bolita del alfil y de la dama
CROWN = 288 - W
band = sym(f"M499 {FOOT}L714 {FOOT}L714 {TOP0}C696 194 702 244 726 288L499 288Z")
beads = [circle(x, 221, 22) for x in (394, 500, 606)]

SET = {
 "pawn": C([sym(f"M499 {FOOT}L696 {FOOT}L696 {TOP0}C672 276 604 312 594 450L499 450Z"), plinth(284, 196), circle(500, 590, 144)],
           solid=[pill(174, 404, 478)], bcuts=[FLOOR]),
 "rook": C([sym(f"M499 {FOOT}L714 {FOOT}L714 {TOP0}C678 250 664 350 664 {500+W}L499 {500+W}Z"), plinth(),
            sym("M499 500L684 500L768 578L768 762L656 762L656 684L572 684L572 762L499 762Z")],
           cuts=[P(f"M450 {TOP0}L450 268C450 340 550 340 550 268L550 {TOP0}Z")], wcuts=[RING], bcuts=[FLOOR, RING]),
 "bishop": C([sym(f"M499 {FOOT}L714 {FOOT}L714 {TOP0}C684 228 592 246 580 330L499 330Z"), plinth(),
              sym("M499 334L598 334C744 404 744 518 672 594C622 646 556 676 499 714Z")],
             solid=[pill(162, 300, 368)], fused=[circle(500, 756, BEAD)],
             cuts=[line("M500 412L500 622", 36), line("M414 538L586 538", 36)], bcuts=[FLOOR]),
 "knight": C([
     # crin en mechones, detrás del cuello
     union(P(f"M470 660L512 734C650 758 762 712 808 612L774 624C830 580 864 510 872 426L840 450C866 392 874 326 862 250L836 284"
       f"C834 236 804 190 752 {TOP0}L752 {FOOT}L640 {FOOT}L600 560Z"),
     # cabeza y cuello
     P(f"M306 {FOOT}L306 {TOP0}C276 222 328 250 392 296C436 328 470 368 466 420C450 396 434 383 414 374C366 352 328 326 306 286"
       f"C298 262 292 240 276 228C256 214 234 218 224 240C178 212 120 234 106 288C94 344 118 394 150 438C188 492 216 534 226 592"
       f"C232 632 254 660 284 684L274 812C330 792 376 756 398 712L446 812C486 788 512 750 520 704C746 690 846 400 720 {FOOT}Z")), plinth(362, 264)],
             round=True, bcuts=[FLOOR],
             cuts=[*crest((512, 722), (738, 690), (829, 400), (702, FOOT)), P("M298 522C316 572 350 608 402 624C396 566 360 524 298 522Z"), drop(192, 366, 22, 150, 311)],
            # quijada: nace del trazo de la garganta y se afina hacia arriba
            wcuts=[P("M466 420L438.6 438.3C456 464.4 481 508 475 545C474 563 500 565 501 548C505 512 496 458 499.2 420Z")],
            marks=[line("M486 468C494 492 496 518 488 546", 26, True)]),
 "queen": C([sym(f"M499 {CROWN}L706 {CROWN}L726 288C750 366 800 484 880 602C800 560 734 506 700 440C720 526 722 616 704 704"
                 "C646 630 602 546 580 450C568 548 542 646 499 734Z"), band, plinth()], round=True,
            fused=[circle(x, y, BEAD) for x, y in ((121, 610), (296, 716), (500, 756), (704, 716), (879, 610))],
            cuts=beads, bcuts=[FLOOR, RIM]),
 "king": C([sym(f"M499 {CROWN}L600 {CROWN}C630 430 594 550 499 640Z"),
            sym(f"M499 {CROWN}L706 {CROWN}L726 288C836 360 930 440 884 536C834 636 634 612 526 446C514 394 508 336 499 306Z"), band, plinth()],
           round=True,
           fused=[P("M454 820L546 820L523 724L546 600L454 600L477 724Z"), P("M394 766L394 682L500 702L606 682L606 766L500 746Z")],
           cuts=beads + [line(d, 24, True) for d in ("M684 340C766 392 834 442 814 496C784 560 658 524 584 410",
                                                     "M316 340C234 392 166 442 186 496C216 560 342 524 416 410")],
           bcuts=[FLOOR, RIM]),
}
