"""Escaque: geométrica, con el rombo como motivo. Uso general e interfaces."""
from geometria import *

STROKE = 46
SLIT = 34

def rhomb(x, y, r):
    """El escaque girado: motivo que comparten las piezas."""
    return P(f"M{x-r} {y}L{x} {y-r}L{x+r} {y}L{x} {y+r}Z")

def base(hw): return rect(500-hw, 0, 500+hw, 132, 34)
BASECUT = line("M0 132L1000 132")

INNER = 132 - STROKE         # los cuerpos bajan hasta aquí para compartir trazo con la peana

def flare(hw, neck, top):
    """Cuerpo acampanado: de la peana (semiancho hw) al cuello."""
    l, r = 500-hw, 500+hw
    return P(f"M{l} {INNER}L{r} {INNER}L{r} 120C{r} 240 {500+neck} 270 {500+neck} {top}L{500-neck} {top}"
             f"C{500-neck} 270 {l} 240 {l} 120Z")

# nombre: (partes, cortes de ambas, cortes solo de las negras, macizos)
# Los macizos van llenos también en las blancas.
PIECES = {}

collar = rect(350, 326, 650, 392, 33)
PIECES["pawn"] = (
    [base(235), flare(185, 84, 380), circle(500, 512, 134)],
    [], [BASECUT, line("M0 400L1000 400", 28)], [collar])

PIECES["rook"] = (
    [base(290), flare(235, 158, 470 + STROKE),
     P("M246 470L754 470L754 716L626 716L626 622L564 622L564 716L436 716L436 622L374 622L374 716L246 716Z")],
    [rhomb(500, 312, 62)], [BASECUT, line("M0 487L1000 487")], [])

PIECES["bishop"] = (
    [base(290), flare(215, 110, 300),
     P("M500 742C400 670 312 580 312 474C312 400 346 350 396 300L604 300C654 350 688 400 688 474C688 580 600 670 500 742Z")],
    [line("M500 474L740 714", 46)], [BASECUT, line("M0 336L1000 336", 28)],
    [rect(326, 262, 674, 328, 33), rhomb(500, 748, 62)])

PIECES["knight"] = (
    [base(290),
     P(f"M268 {INNER}L268 120C268 262 412 306 430 424C392 388 348 384 312 366L262 324C214 298 150 356 172 414"
       f"L292 612C302 640 304 664 304 700L304 792C338 780 362 758 380 728L414 812C450 790 472 754 482 712C650 690 764 520 752 120L752 {INNER}Z")],
    [line("M470 620C590 572 640 420 636 124"), rhomb(366, 556, 40)], [BASECUT], [])

PIECES["queen"] = (
    [base(290),
     P(f"M268 {INNER}L732 {INNER}L732 120L742 250L852 612L672 450L644 712L500 520L356 712L328 450L148 612L258 250L268 120Z")],
    [line("M0 262L1000 262"), rhomb(500, 354, 46)], [BASECUT],
    [rhomb(x, y, 62) for x, y in ((148, 612), (356, 712), (644, 712), (852, 612))])

PIECES["king"] = (
    [base(290),
     P(f"M268 {INNER}L732 {INNER}L732 120L742 250C850 330 880 420 836 500C780 590 620 590 500 500"
       "C380 590 220 590 164 500C120 420 150 330 258 250L268 120Z")],
    [line("M0 262L1000 262"), rhomb(500, 372, 46)], [BASECUT],
    [rect(454, 496, 546, 806), rect(376, 640, 624, 728)])

def silhouette(n):
    parts, _, _, solid = PIECES[n]; return union(*parts, *solid)
def black(n):
    _, cut, bcut, _ = PIECES[n]; return minus(silhouette(n), union(*cut, *bcut))
def white(n):
    parts, cut, _, solid = PIECES[n]
    rings = [inter(p, stroked(p, 2*STROKE, join=pathops.LineJoin.MITER_JOIN)) for p in parts]
    inside = union(*parts[1:])
    return union(*rings, *solid, *[inter(inside, c) for c in cut])

SET = {n: dict(white=white(n), black=black(n), sil=silhouette(n), shade=None) for n in PIECES}
