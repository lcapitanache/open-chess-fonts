"""Blitz: formas mínimas y trazo grueso. Notación en línea e iconos muy pequeños."""
from geometria import *

W = 62
def C(p, **k): return compose([p], w=W, gap=0, **k)
def foot(hw=310): return rect(500-hw, 0, 500+hw, 176, 30)
slit = line("M0 176L1000 176", 44)

SET = {
 "pawn": C(union(foot(256), sym("M499 150L664 150L590 440L499 440Z"), circle(500, 560, 176)), bcuts=[slit]),
 "rook": C(union(foot(), rect(290, 150, 710, 520), P("M216 470L784 470L784 780L638 780L638 676L573 676L573 780L427 780L427 676L362 676L362 780L216 780Z")), bcuts=[slit]),
 "bishop": C(union(foot(), sym("M499 150L640 150C800 330 760 560 499 826Z")), cuts=[line("M520 470L760 710", 58)], bcuts=[slit]),
 "knight": C(union(foot(), P("M270 150C276 260 370 300 400 400L262 306L130 400L262 620L250 806L376 724L432 832L510 716C700 660 790 480 760 150Z")),
             cuts=[circle(388, 560, 42)], bcuts=[slit]),
 "queen": C(union(foot(), sym("M499 150L730 150L880 640L668 470L499 760Z")), fused=[circle(x, y, 74) for x, y in ((136, 650), (500, 762), (864, 650))], bcuts=[slit]),
 "king": C(union(foot(), sym("M499 150L720 150C940 330 900 600 700 600C610 600 540 560 499 500Z")),
           fused=[rect(443, 490, 557, 860), rect(346, 650, 654, 764)], bcuts=[slit]),
}
