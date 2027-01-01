"""Gambito: clásica de libro, curvas de torno y detalle de grabado. Diagramas impresos."""
from geometria import *

W = 33                       # contorno de las blancas
TOP0 = 152                   # altura de la peana
FOOT = TOP0 - W              # las partes apoyadas bajan un trazo para compartir la línea de unión
def plinth(hw=334, top=214):
    b, t = 500+hw, 500+top
    return sym(f"M499 0L{b-28} 0C{b+4} 0 {b+4} 66 {b-28} 74C{(b+t)/2} 90 {t+12} 112 {t} {TOP0}L499 {TOP0}Z")
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def slit(y): return line(f"M0 {y}L1000 {y}", 24)
def C(parts, **k): return compose(parts, w=W, gap=24, **k)

FLOOR, RIM = slit(TOP0 + 12), slit(300)      # huecos rectos en las negras
RING = line("M200 596L800 596", 26)
CROWN = 288 - W
band = sym(f"M499 {FOOT}L714 {FOOT}L714 {TOP0}C696 194 702 244 726 288L499 288Z")
beads = [circle(x, 221, 22) for x in (394, 500, 606)]

SET = {
 "pawn": C([sym(f"M499 {FOOT}L696 {FOOT}L696 {TOP0}C672 276 604 312 594 450L499 450Z"), plinth(284, 196), circle(500, 590, 144)],
           solid=[pill(174, 404, 478)], bcuts=[FLOOR]),
 "rook": C([sym(f"M499 {FOOT}L714 {FOOT}L714 {TOP0}C678 250 664 350 664 {500+W}L499 {500+W}Z"), plinth(),
            sym("M499 500L684 500L768 578L768 762L656 762L656 684L572 684L572 762L499 762Z")],
           cuts=[P(f"M450 {TOP0}L450 268C450 340 550 340 550 268L550 {TOP0}Z")], wcuts=[RING], bcuts=[FLOOR, RING]),
 "bishop": C([sym(f"M499 {FOOT}L714 {FOOT}L714 {TOP0}C694 236 640 256 628 330L499 330Z"), plinth(),
              sym("M499 334L636 334C748 418 744 532 672 612C622 666 550 704 499 752Z")],
             solid=[pill(204, 298, 370)], fused=[circle(500, 770, 48)],
             cuts=[line("M500 424L500 642", 36), line("M414 556L586 556", 36)], bcuts=[FLOOR]),
 "knight": C([
     # crin en mechones, detrás del cuello
     horse(f"M400 660L424 716C520 736 610 700 668 606L640 618C692 580 734 520 746 436L716 462"
           f"C748 408 762 340 754 262L726 300C732 240 708 190 690 {TOP0}L690 {FOOT}L560 {FOOT}L480 500Z"),
     # cabeza y cuello
     horse(f"M264 {FOOT}L264 {TOP0}C236 222 240 266 298 294C372 330 448 362 444 428C424 394 380 384 342 396C324 382 302 358 278 340"
           f"C256 326 232 332 222 352C190 348 154 378 158 422C162 466 188 494 206 532C224 578 242 640 288 686"
           f"L288 764C328 752 362 722 376 694L402 784C434 760 452 730 456 696C580 634 646 420 606 {FOOT}Z"), plinth(362, 264)],
             round=True,
             cuts=[P("M252 572C274 608 318 614 350 594C334 556 288 546 252 572Z")],
             # en las blancas la fosa nasal se funde con el contorno; en las negras se dibuja solo lo que asoma
             wcuts=[line("M178 432L197 452", 30, True)],
             bcuts=[FLOOR], marks=[union(circle(204, 456, 16), P("M211.9 442.1L171 418L189.6 463.0Z"))]),
 "queen": C([sym(f"M499 {CROWN}L706 {CROWN}L726 288C750 366 800 484 880 602C800 560 734 506 700 440C720 526 722 616 704 704"
                 "C646 630 602 546 580 450C568 548 542 646 499 734Z"), band, plinth()], round=True,
            fused=[circle(x, y, 46) for x, y in ((121, 610), (296, 716), (500, 756), (704, 716), (879, 610))],
            cuts=beads, bcuts=[FLOOR, RIM]),
 "king": C([sym(f"M499 {CROWN}L600 {CROWN}C630 430 594 550 499 640Z"),
            sym(f"M499 {CROWN}L706 {CROWN}L726 288C836 360 930 440 884 536C834 636 634 612 526 446C514 394 508 336 499 306Z"), band, plinth()],
           round=True,
           fused=[P("M454 820L546 820L523 724L546 600L454 600L477 724Z"), P("M394 766L394 682L500 702L606 682L606 766L500 746Z")],
           cuts=beads + [line(d, 24, True) for d in ("M684 340C766 392 834 442 814 496C784 560 658 524 584 410",
                                                     "M316 340C234 392 166 442 186 496C216 560 342 524 416 410")],
           bcuts=[FLOOR, RIM]),
}
