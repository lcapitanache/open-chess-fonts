"""Relieve: piezas torneadas, redondas, con volumen en color. Tableros de pantalla."""
from geometria import *

W = 33                       # contorno de las blancas
def pill(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, (y1-y0)/2)
def slit(y): return line(f"M0 {y}L1000 {y}", 22)
EYE = "M304 542C312 580 336 612 374 624C372 584 346 550 304 542Z"   # almendra; el trazo le redondea las puntas
def C(parts, **k): return compose(parts, w=W, gap=22, round=True, **k)
STEP = 192                   # altura del segundo escalón de la peana
IN = STEP - W
def foot(hw): return [pill(hw-48, 80, STEP), pill(hw, 0, 114)]
def body(hw, neck, top):
    return sym(f"M499 {IN}L{500+hw} {IN}L{500+hw} {STEP}C{500+hw-10} 300 {500+neck} 300 {500+neck} {top}L499 {top}Z")
BEAD = 66                    # bolita del alfil y de la dama
FLOOR = slit(STEP + 11)

def crest(*c, base=STEP):
    """Línea de la crin en dos tramos, abierta en el centro del cuello."""
    return taper(c, 0, .44, 32, 20), inter(taper(c[::-1], 0, .32, 36, 20), rect(0, base, 1000, 1000))

SET = {
 "pawn": C([body(196, 104, 430), *foot(280), circle(500, 588, 156)], solid=[pill(180, 398, 474)], bcuts=[FLOOR]),
 "rook": C([body(236, 172, 512 + W), *foot(334),
            union(rect(214, 512, 786, 660, 46), *(rect(x, 580, x+152, 768, 32) for x in (214, 424, 634)))], bcuts=[FLOOR]),
 "bishop": C([body(228, 102, 400), *foot(334), sym("M499 402L612 402C746 484 738 608 499 736Z")],
             solid=[pill(186, 364, 440)], fused=[circle(500, 770, BEAD)],
             cuts=[line("M524 500C578 542 630 600 676 716", 42)], bcuts=[FLOOR, slit(451)]),
 "knight": C([union(P(f"M490 742C806 762 926 510 792 {IN}L640 {IN}L600 560L450 660Z"),
              P(f"M308 {IN}L308 {STEP}C280 254 330 280 392 322C434 351 470 386 466 438C448 414 430 399 410 388C364 362 328 334 306 296"
                f"C298 274 290 256 274 246C254 238 232 242 224 262C176 236 120 258 106 310C96 364 122 412 154 456C194 510 218 546 230 604"
                f"C236 644 258 672 288 694C272 742 270 788 286 834C340 818 382 784 400 736C404 778 420 810 452 836C492 804 518 762 520 714"
                f"C736 698 826 410 722 {IN}Z")), *foot(356)],
             cuts=[*crest((514, 731), (732, 704), (809, 410), (704, IN)), union(P(EYE), line(EYE, 22, True)), line("M168 354L194 386", 40, True)],
             # quijada: nace del trazo de la garganta y se afina hacia arriba
             wcuts=[P("M466 438L439.6 457.8C458 482.3 480 526 474 563C473 582 501 584 502 566C506 530 496 476 499.2 438Z")],
             marks=[line("M486 486C494 510 496 536 488 564", 28, True)], bcuts=[FLOOR]),
 "queen": C([body(232, 140, 410), *foot(334),
             union(sym("M499 398L638 398C676 516 790 552 852 652L499 700Z"),
                   *(circle(x, y, 74) for x, y in ((170, 642), (332, 682), (500, 694), (668, 682), (830, 642))))],
            solid=[pill(212, 362, 436)], fused=[circle(500, 804, BEAD)], bcuts=[FLOOR]),
 "king": C([body(232, 140, 410), *foot(334),
            sym("M499 398L638 398C690 466 872 470 872 592C872 686 660 700 499 626Z")],
           solid=[pill(212, 362, 436)], bcuts=[FLOOR, slit(447)],
           fused=[union(rect(446, 616, 554, 870, 20), rect(360, 706, 640, 806, 28))]),
}
