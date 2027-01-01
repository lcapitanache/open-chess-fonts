"""Voluta: fustes rectos y curvas de capitel jónico. Portadas, tableros y títulos."""
from geometria import *

W = 33                       # contorno de las blancas
TOP0 = 100                   # altura de la losa
IN = TOP0 - W
RING = line("M0 632L1000 632", 22)
FLOOR = line("M0 112L1000 112", 24)

def slab(hw=334): return rect(500-hw, 0, 500+hw, TOP0, 8)
def C(parts, **k): return compose(parts, w=W, gap=24, bcuts=[FLOOR, *k.pop("bcuts", ())], **k)
def profile(hw, neck, top, k=1):
    """Perfil de trompa: arranca casi horizontal en la losa y sube recto al cuello."""
    y = TOP0 + (top-TOP0)*.62
    X = lambda v: f"{500+k*v:.1f}"
    return (f"{X(hw)} {TOP0}C{X(hw*.62+neck*.38)} {TOP0+34} {X(neck)} {TOP0+(y-TOP0)*.5:.0f} {X(neck)} {y:.0f}L{X(neck)} {top}")
def trumpet(hw, neck, top):
    return sym(f"M499 {IN}L{500+hw} {IN}L{profile(hw, neck, top)}L499 {top}Z")
def flutes(hw, neck, top, ks, y0, y1, w=20):
    """Estrías: repiten el perfil a escala, como las acanaladuras de una columna."""
    return inter(rect(0, y0, 1000, y1), union(*(line("M" + profile(hw, neck, top, k), w) for k in ks)))
def plate(hw, y0, y1): return rect(500-hw, y0, 500+hw, y1, 6)
def spiral(cx, cy, r, quarters, k=.76, flip=1, lead=""):
    """Voluta: cuartos de círculo de radio decreciente que empiezan arriba y giran hacia fuera."""
    q, d = .5523, f"M{cx:.1f} {cy+r:.1f}"
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for i in range(quarters):
        (ax, ay), (bx, by) = dirs[i % 4], dirs[(i+1) % 4]
        p = lambda u, v: f"{cx+flip*u:.1f} {cy+v:.1f}"
        d += f"C{p(r*(ax+q*bx), r*(ay+q*by))} {p(r*(bx+q*ax), r*(by+q*ay))} {p(r*bx, r*by)}"
        n = r*k; cx, cy, r = cx+flip*(r-n)*bx, cy+(r-n)*by, n
    return d

def merlons(x0, y0, x1, y1):
    """Cabeza de torre: muros rectos y almenas separadas por ranuras de fondo redondo."""
    gaps = union(*(union(circle(x, y0, 36), rect(x-36, y0, x+36, 800)) for x in (405, 595)))
    return minus(sym(f"M499 468L656 468C660 536 704 576 {x1} 588L{x1} {y1}L499 {y1}Z"), gaps)
def scroll(f):
    """Voluta de la corona: sube desde el centro y se enrosca en el lóbulo."""
    s = spiral(500+f*248, 538, 84, 7, k=.76, flip=f)
    return f"M{500+f*72} 402C{500+f*110} 500 {500+f*170} 622 {500+f*248} 622" + s[s.index("C"):]
def tendril(f):
    """El motivo del rey, ceñido a la corona de la dama: sube desde el centro y se enrosca."""
    s = spiral(500+f*106, 448, 50, 5, k=.72, flip=f)
    return f"M{500+f*22} 390C{500+f*30} 448 {500+f*56} 498 {500+f*106} 498" + s[s.index("C"):]
def mane(*ds): return union(*(line(d, 22, True) for d in ds))

SET = {
 "pawn": C([trumpet(226, 104, 420), slab(270), circle(500, 602, 146)], solid=[plate(170, 408, 456)],
           cuts=[flutes(226, 104, 420, (-.4, .4), 142, 372), line("M478 682C432 668 408 624 418 574", 22, True)]),
 "rook": C([trumpet(286, 156, 520), slab(), merlons(222, 704, 778, 776)],
           cuts=[flutes(286, 156, 520, (-.5, 0, .5), 142, 432)], wcuts=[RING], bcuts=[RING]),
 "bishop": C([trumpet(270, 102, 370), slab(), sym("M499 376L602 376C716 432 744 530 684 620C628 700 530 728 500 850L499 850Z")],
             solid=[plate(180, 336, 390)],
             cuts=[flutes(270, 102, 370, (-.42, .42), 142, 300), line("M524 470L780 726", 34),
                   line("M500 690C410 640 356 590 356 520C356 492 363 470 376 453", 22, True)]),
 "knight": C([P(f"M290 {IN}L290 {TOP0}C262 196 322 236 390 292C436 330 472 372 468 430C450 404 432 391 410 381C362 360 322 334 300 290"
                f"C292 264 284 242 266 230C246 216 224 222 214 244C170 218 116 240 102 294C90 348 116 400 150 446C190 502 226 548 240 606"
                f"C248 646 264 672 288 698C282 742 280 790 288 834C340 812 380 780 402 736L446 844C490 812 514 776 522 728"
                f"C732 704 852 530 840 320C836 230 814 160 796 {TOP0}L794 {IN}Z"), slab(346)], round=True,
             cuts=[P("M302 532C318 584 354 620 408 636C402 576 364 534 302 532Z"), P("M210 378C222 350 206 320 164 308C162 340 178 368 210 378Z"),
                   mane("M524 654C620 604 668 460 628 128", "M600 642C690 578 732 440 700 128", "M672 606C728 544 774 450 764 282")],
             # quijada: nace del trazo de la garganta y se afina hacia arriba
             wcuts=[P("M468 430L440 416L423.6 428.9C446 450 482 508 478 556C477 574 503 576 504 559C508 522 498 468 501.2 430Z")],
             marks=[line("M488 478C496 502 498 528 490 556", 24, True)]),
 "queen": C([sym("M499 300L676 300C716 412 794 546 888 668C800 640 744 600 700 540C696 610 698 670 706 742C640 700 604 650 584 580C560 640 530 690 500 770L499 770Z"),
             trumpet(280, 172, 330), slab()],
            round=True, solid=[plate(212, 290, 340)], fused=[circle(x, y, 40) for x, y in ((112, 676), (294, 750), (500, 786), (706, 750), (888, 676))],
            cuts=[flutes(280, 172, 330, (-.5, 0, .5), 142, 262),
                  line("M500 502L500 612", 20, True), *(line(tendril(f), 20, True) for f in (1, -1))]),
 "king": C([sym("M499 307L710 307L710 340C818 380 896 444 896 548C896 640 820 694 736 680C640 664 560 600 500 510L499 510Z"),
            trumpet(280, 172, 330), slab()],
           solid=[plate(212, 290, 340)],
           fused=[P("M462 552L500 506L538 552L520 700C560 696 590 690 616 674L616 772C590 756 560 750 520 748L540 856L460 856L480 748C440 750 410 756 384 772L384 674C410 690 440 696 480 700Z")],
           bcuts=[line("M0 352L1000 352", 24)], cuts=[flutes(280, 172, 330, (-.5, 0, .5), 142, 262)]
                + [line(scroll(f), 22, True) for f in (1, -1)]),
}
