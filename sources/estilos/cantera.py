"""Cantera: solo líneas rectas, facetas de piedra tallada. Títulos, carteles y logotipos."""
from geometria import *

W = 32
def C(parts, **k):
    k.setdefault("shade", rect(500, -10, 1000, 900)); return compose(parts, w=W, gap=20, **k)
def foot(k=1): return move(sym("M499 0L806 0L760 124L499 124Z"), a=k, x=500*(1-k))
def ridge(y0, y1): return line(f"M500 {y0}L500 {y1}", 22)
def cone(hw, neck, top): return sym(f"M499 104L{500+hw} 104L{500+neck} {top}L499 {top}Z")

band = sym("M499 104L690 104L668 262L499 262Z")
SET = {
 "pawn": C([cone(170, 60, 420), foot(.86), sym("M499 420L584 420L650 550L584 680L499 680Z"), sym("M499 376L654 376L612 446L499 446Z")],
           cuts=[ridge(0, 690)]),
 "rook": C([cone(200, 130, 510), foot(), sym("M499 490L650 490L730 572L730 746L622 746L622 660L560 660L560 746L499 746Z")],
           cuts=[ridge(0, 760)]),
 "bishop": C([cone(190, 90, 350), foot(), sym("M499 366L610 366L700 510L499 806Z"), sym("M499 316L686 316L640 392L499 392Z")],
             cuts=[ridge(0, 820), line("M500 500L700 700", 40)]),
 "knight": C([P("M300 104L336 270L466 410L330 384L250 300L166 346L176 440L286 640L268 786L372 700L402 816L480 706L646 610L738 430L752 104Z"), foot()],
             cuts=[P("M290 566L382 604L352 540Z"), line("M402 830L432 650L560 480L500 0", 22)],
             shade=P("M402 830L432 650L560 480L500 -10L900 -10L900 830Z")),
 "queen": C([sym("M499 242L684 242L866 656L700 500L676 762L572 520L499 820Z"), band, foot()], cuts=[ridge(0, 830)]),
 "king": C([sym("M499 242L684 242L826 470L734 612L584 612L499 530Z"), band, foot()],
           fused=[P("M500 500L546 560L546 660L630 640L630 766L546 746L562 846L438 846L454 746L370 766L370 640L454 660L454 560Z")],
           cuts=[ridge(0, 480)]),
}
