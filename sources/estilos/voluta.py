"""Voluta: fustes rectos y curvas de capitel jónico. Portadas, tableros y títulos."""
import math
import pathops
from geometria import *
from estilos.boj import trazo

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

# --- Caballo -------------------------------------------------------------------------------------------------
PECHO = "M318 84C255 84 212 138 212 205C212 290 318 350 380 400C424 436 470 464 470 500C430 500 388 488 349 472"
CARA = ("C342 470 328 465 319 458C312 454 308 446 303 439C298 431 297 422 291 416C284 409 272 403 266 400C262 403 254 410 246 411"
        "C229 414 207 412 195 411C192 417 188 426 186 430C183 435 176 443 168 446C162 449 151 448 146 447C148 456 153 473 156 486"
        "C159 499 161 512 164 524C167 533 167 544 173 551C181 560 193 566 203 573C219 584 235 594 251 605C266 616 280 627 294 638"
        "C310 650 326 663 342 675C359 688 375 702 393 713C407 722 421 731 436 738C450 744 464 748 479 752C492 757 509 762 518 765"
        "C520 769 524 777 528 782C535 790 543 798 551 805C558 812 569 820 575 824C578 817 585 803 588 791C591 780 592 768 594 757"
        "C595 746 596 731 596 724")
LOMO = "L796 290C802 262 794 244 762 230C708 206 668 160 654 84Z"
GARGANTA = [(349, 472), (388, 488), (430, 500), (470, 500)], [(470, 500), (530, 500), (606, 512), (602, 596)]
# Mechones: lomo hasta la punta, panza hasta la muesca y línea interior que prolonga la panza.
MECHONES = [
    ("L596 724C650 728 690 690 722 670C748 654 775 654 ", [(808, 674), (806, 624), (780, 592), (742, 590)], [(742, 590), (696, 588), (644, 620), (640, 676)]),
    ("L764 594C776 570 768 542 780 518C792 498 812 496 ", [(845, 510), (841, 462), (812, 440), (776, 440)], [(776, 440), (734, 440), (700, 476), (702, 534)]),
    ("L798 444C806 420 798 392 808 370C818 350 838 347 ", [(871, 361), (865, 314), (834, 290), (796, 290)], [(796, 290), (754, 290), (718, 328), (720, 386)])]
OJO = "M360 639C380 643 399 649 416 657C422 632 407 614 389 614C375 614 364 625 360 639Z"

def bez(p, n=14):
    """Puntos de una curva de Bézier, para darle grosor variable con trazo()."""
    return [tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t*t*c + t**3*d for a, b, c, d in zip(*p)) for t in (i/n for i in range(n+1))]
def prolonga(panza, linea, w, negra):
    """Línea interior que sigue al contorno: en las blancas arranca con su grosor y se afina sin escalón."""
    b = bez(linea)
    if negra: return trazo(b[3:], [w, w, w, w*.7])
    a = [(x-dx, y+3.2) for (x, y), dx in zip(bez(panza)[6:-1], (2.5, 2.2, 1.9, 1.5, 1, .6, .3, 0))]
    b = [(x, y+3.2*max(0, 1-i/6)) for i, (x, y) in enumerate(b)]
    return trazo(a+b, [w*1.5]*len(a) + [w*(1.5-.5*min(1, i/7)-.3*max(0, (i-9)/5)) for i in range(len(b))])
def voluta_pecho(w, cx=520, cy=250, r=109, k=.745):
    """Nace de la losa, sube por la izquierda y se enrosca hacia dentro en una sola curva."""
    def f(a):
        t, q = math.radians(a), r*k**((180-a)/90); return cx+q*math.cos(t), cy+q*math.sin(t)
    (x, y), (u, v) = f(180), f(179); h = math.hypot(u-x, v-y)
    return trazo(bez([(512, 78), (450, 108), (x-88*(u-x)/h, y-88*(v-y)/h), (x, y)], 12)[:-1] + [f(a) for a in range(180, -430, -12)], [w, w])

def caballo(w=22):
    punto = lambda p: f"{p[0]} {p[1]}"
    crin = "".join(a + punto(p[0]) + "C" + " ".join(map(punto, p[1:])) for a, p, _ in MECHONES)
    sil = P(PECHO + CARA + crin + LOMO)
    sil = inter(union(sil, stroked(sil, 26, join=pathops.LineJoin.MITER_JOIN, limit=6)), rect(0, IN, 1000, 1000))
    def lineas(negra):
        return union(P(OJO), trazo([(219, 536), (209, 524), (200, 510)], [w*1.1, w*.8]),   # ojo y nariz
                     trazo(bez([(208, 447) if negra else (181, 442), (226, 450), (241, 464), (275, 469)]), [w, w, w*.8]),   # boca
                     trazo([(633, 481), (572, 389)], [w, w*.9]), trazo([(519, 745) if negra else (518, 765), (510, 728), (509, 703)], [w, w*.7]),   # cuello y oreja
                     trazo(bez([(706, 280), (650, 254), (602, 190), (603, 100)]), [w*.7, w, w]), voluta_pecho(w),
                     prolonga(*GARGANTA, w, negra), *(prolonga(p, l, w, negra) for _, p, l in MECHONES))
    r = C([sil, slab(346)], round=True, wcuts=[lineas(False)])
    blancos = inter(inter(lineas(True), rect(0, 104, 1000, 900)), inset(sil, 16))    # en la negra no tocan el perfil
    return dict(r, **{k: minus(r[k], blancos) for k in ("black", "open", "body")})

SET = {
 "pawn": C([trumpet(226, 104, 420), slab(270), circle(500, 602, 146)], solid=[plate(170, 408, 456)],
           cuts=[flutes(226, 104, 420, (-.4, .4), 142, 372), line("M478 682C432 668 408 624 418 574", 22, True)]),
 "rook": C([trumpet(286, 156, 520), slab(), merlons(222, 704, 778, 776)],
           cuts=[flutes(286, 156, 520, (-.5, 0, .5), 142, 432)], wcuts=[RING], bcuts=[RING]),
 "bishop": C([trumpet(270, 102, 370), slab(), sym("M499 376L602 376C716 432 744 530 684 620C628 700 530 728 500 850L499 850Z")],
             solid=[plate(180, 336, 390)],
             cuts=[flutes(270, 102, 370, (-.42, .42), 142, 300), line("M524 470L780 726", 34),
                   line("M500 690C410 640 356 590 356 520C356 492 363 470 376 453", 22, True)]),
 "knight": caballo(),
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
