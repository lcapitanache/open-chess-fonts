"""Fichas: piezas planas con un canto propio, con la figura de un estilo de Marfil o con su inicial.

conjunto("Moneda") da el juego de una ficha con pieza; conjunto("Casino EN") y conjunto("Casino ES"),
los de una ficha con iniciales en inglés o en español.
"""
import importlib
from geometria import *
from estilos.capitel import CX, CY, NAMES, pol, disc, groove

R, EDGE_W = 436, 24
def poly(*pts): return P("M"+"L".join(f"{x:.2f} {y:.2f}" for x, y in pts)+"Z")
def around(n, f, off=0): return union(*(f(off+360*k/n) for k in range(n)))
def sector(r0, r1, a, da): return inter(minus(disc(r1), disc(r0)), poly((CX, CY), pol(r1*1.3, a-da), pol(r1*1.3, a+da)))
def inset(p, d): return minus(p, stroked(p, 2*d))
def soft(p, r):
    """Redondea las esquinas salientes."""
    q = inset(p, r); return union(q, stroked(q, 2*r, join=pathops.LineJoin.ROUND_JOIN))

# ---------- letras ----------
def letter(c, H, w, h, slab=0):
    """w: grueso de las astas; h: grueso de las horizontales; slab: alto de los remates."""
    def half(x0, xs, x1, y0, y1):
        k, ry, rx = .5523, (y1-y0)/2, x1-xs; m = (y0+y1)/2
        return P(f"M{x0} {y0}L{xs} {y0}C{xs+rx*k} {y0} {x1} {m-ry*k} {x1} {m}C{x1} {m+ry*k} {xs+rx*k} {y1} {xs} {y1}L{x0} {y1}Z")
    def bowl(far, y0, y1, xs):
        t = w*1.04; rx = far-xs
        return minus(half(0, xs, far, y0, y1), half(w, max(w+1, min(xs, far-t-(y1-y0)/2+h)), far-t, y0+h, y1-h))
    def o(rx, ry):
        k = .5523; m = H/2
        return P(f"M{-rx} {m}C{-rx} {m-ry*k} {-rx*k} {m-ry} 0 {m-ry}C{rx*k} {m-ry} {rx} {m-ry*k} {rx} {m}C{rx} {m+ry*k} {rx*k} {m+ry} 0 {m+ry}C{-rx*k} {m+ry} {-rx} {m+ry*k} {-rx} {m}Z")
    def foot(x0, x1, y, v):
        """Remate con una curva corta que lo une al asta (x0..x1)."""
        e, b = w*.42, slab*.55
        return P(f"M{x0-e} {y}L{x1+e} {y}L{x1+e} {y+v*slab}L{x1+b} {y+v*slab}C{x1+b*.4} {y+v*slab} {x1} {y+v*(slab+b*.4)} {x1} {y+v*(slab+b)}"
                 f"L{x0} {y+v*(slab+b)}C{x0} {y+v*(slab+b*.4)} {x0-b*.4} {y+v*slab} {x0-b} {y+v*slab}L{x0-e} {y+v*slab}Z") if slab else None
    def U(*ps): return union(*(p for p in ps if p is not None))
    box, stem = rect(-600, 0, 900, H), rect(0, 0, w, H)
    left = lambda top=1, bot=1: [foot(0, w, H, -1) if top else None, foot(0, w, 0, 1) if bot else None]
    dfoot = lambda x0, x1, y, v, a=.32, b=.32: rect(x0-w*a, min(y, y+v*slab), x1+w*b, max(y, y+v*slab)) if slab else None
    ov = H*.014; W = H*(1+(w/H-.19)*1.7)         # cuanto más gruesa, más ancha
    if c == "T":
        a = W*.40; r = U(rect(-w/2, 0, w/2, H), rect(-a, H-h, a, H), foot(-w/2, w/2, 0, 1))
        if slab: r = U(r, *(poly((s*a, H), (s*a, H-h-slab*1.5), (s*(a-slab*.8), H-h-slab*1.5), (s*(a-slab*1.25), H-h), (s*(a-slab*1.25), H)) for s in (-1, 1)))
        return r
    if c == "D": return U(stem, *left(), bowl(W*.84, 0, H, W*.84-H*.5))
    if c == "P": return U(stem, *left(), bowl(W*.70, H*.37, H, W*.70-H*.315))
    if c == "R":
        y, f = H*.41, W*.74
        leg = inter(poly((f*.38, y+h*.6), (f*.38+w*1.16, y+h*.6), (f+w*.10, 0), (f-w*1.06, 0)), box)
        return U(stem, *left(), bowl(W*.69, y, H, W*.69-H*.295), leg, dfoot(f-w*1.0, f+w*.08, 0, 1, .12, .3))
    if c == "B":
        m = H*.515; h *= .92
        return U(stem, *left(), bowl(W*.66, m-h/2, H, W*.66-(H-m+h/2)/2), bowl(W*.715, 0, m+h/2, W*.715-(m+h/2)/2))
    if c in "CQ":
        r = minus(o(H*.485, H/2+ov), o(H*.485-w*1.06, H/2+ov-h*1.02))
        if c == "Q":
            return U(r, inter(stroked(P(f"M{H*.065} {H*.308}L{H*.60} {-H*.17}"), w*.86), rect(-900, -ov, 900, H)))
        if slab:
            r = minus(r, rect(H*.20, H*.30, 900, H*.66)); x = H*.455
            return U(minus(r, rect(H*.30, H*.5, 900, H*2)), inter(r, rect(-900, H*.5, x, H*2)), rect(x-slab*.95, H*.62, x, H+ov))
        return minus(r, poly((0, H/2), (900, H/2+900*.72), (900, H/2-900*.72)))
    if c == "K":
        x = H*(.78+(w/H-.19)*1.4); th, yu = w*1.14, H*.545
        m = (H-yu)/(x-th-w); low = lambda t: H-m*(x-t)
        arm = poly((w*.5, yu-m*w*.5), (x-th, H), (x, H), (w*.5, max(low(w*.5), 0)))
        px = w+H*(.085+(.06 if slab else 0)); e, tl = x+H*.03, w*1.16; k = (e-tl-px)/low(px)      # pierna: nace bajo el brazo
        leg = inter(poly((e-tl, 0), (e, 0), (e-k*H, H), (e-tl-k*H, H)), poly((w, yu), (x-th, H), (900, H), (900, 0), (w, 0)))
        return U(stem, *left(), arm, leg, dfoot(e-tl, e, 0, 1, .1, .25), dfoot(x-th, x, H, -1, .25, .2))
    if c == "N":
        v, x = w*.90, W*.80; d = w*1.18
        return U(rect(0, 0, v, H), rect(x-v, 0, x, H), poly((0, H), (d, H), (x, 0), (x-d, 0)),
                 foot(0, v, 0, 1), foot(x-v, x, H, -1), inter(foot(0, v, H, -1), rect(-900, 0, v, H)) if slab else None)
    if c == "A":
        e, l = W*.47, w*1.06; a = l*.56
        legs = [poly((s*-e, 0), (s*(-e+l), 0), (s*(-a+l), H), (s*-a, H)) for s in (1, -1)]
        bar = inter(rect(-e, H*.20, e, H*.20+h*.92), poly((-e, 0), (-a, H), (a, H), (e, 0)))
        return U(*legs, bar, dfoot(-e, -e+l, 0, 1, .3, .18), dfoot(e-l, e, 0, 1, .18, .3))
OPT = {"P": .035, "D": .012, "C": .012}      # corrección óptica del centrado
def place(g, c, H):
    x0, _, x1, _ = g.bounds
    return move(g, x=CX-(x0+x1)/2+H*OPT.get(c, 0), y=CY-H/2)
def figura(style, n):
    """La pieza negra sin el filo del perfil."""
    p = importlib.import_module("estilos."+style).SET[n]["open"]
    if (style, n) == ("escaque", "rook"):      # el corte baja al pie de las almenas para no dejar una tira suelta
        p = minus(union(p, rect(218, 489, 782, 552)), rect(0, 455, 1000, 490))
    return p
def piece(style, n, s, cy=CY):
    p = figura(style, n); x0, y0, x1, y1 = p.bounds
    if n == "pawn": s *= 1.12
    return move(p, a=s, d=s, x=CX-s*((x0+x1)/2 if n == "knight" else 500), y=cy-s*(y0+y1)/2)

# ---------- cuerpos: (silueta, línea, sombra del canto, tonos) ----------
def moneda():
    return disc(R), union(groove(335, 14), around(36, lambda a: circle(*pol(377, a), 13.5))), minus(disc(424), disc(335)), None
def talla():
    """Sin líneas: el bisel se dibuja solo con el tono de sus ocho caras, iluminadas desde arriba a la izquierda."""
    o = lambda r: poly(*(pol(r, 22.5+45*k) for k in range(8)))
    out, inn = o(470), o(376); tones = {"w": [], "b": []}
    for a in range(0, 360, 45):
        lit = (1+math.cos(math.radians(a-125)))/2
        face = inter(minus(out, inn), poly((CX, CY), pol(700, a-22.5), pol(700, a+22.5)))
        tones["w"].append((inter(face, inset(out, 14)), "#000000%02X" % round(255*(.03+.20*(1-lit)))))
        tones["b"].append((inter(face, inner(out)), "#FFFFFF%02X" % round(255*(.03+.17*lit))))
    return out, None, None, tones
def escudo():
    b = P("M132 790L868 790L868 430C868 226 712 62 500 -54C288 62 132 226 132 430Z")
    s = 1.04; b = move(b, a=s, d=s, x=CX-500*s, y=CY-368*s)
    return b, minus(inset(b, 54), inset(b, 67)), minus(b, inset(b, 60)), None
def casino():
    ins = around(8, lambda a: sector(333, 413, a, 8.2), 22.5)
    pips = around(8, lambda a: poly(pol(402, a), pol(375, a+3.7), pol(348, a), pol(375, a-3.7)))
    return disc(R), union(ins, pips, groove(333, 14)), minus(disc(424), disc(333)), None
def sello():
    b = union(disc(390), around(18, lambda a: circle(*pol(374, a), 67)))
    return b, union(groove(324, 14), around(18, lambda a: circle(*pol(378, a), 15))), minus(inset(b, 10), disc(324)), None
def torno():
    return disc(R), union(around(60, lambda a: sector(384, 413, a, 1.45)), groove(378, 13), groove(340, 10)), minus(disc(378), disc(340)), None
def roseton():
    def petal(a):
        r, c, tip, b = 29, 371, 300, 74      # gota de lados cóncavos, con la punta hacia el centro
        x, y = pol(c, a); n = 4; st = (360-2*b)/n; g = 4/3*math.tan(math.radians(st/4))
        pt = lambda t, k=0: (x+r*(math.cos(math.radians(t))-k*math.sin(math.radians(t))), y+r*(math.sin(math.radians(t))+k*math.cos(math.radians(t))))
        f = lambda p: f"{p[0]:.2f} {p[1]:.2f}"; t0 = a+180+b
        return P(f"M{f(pol(tip, a))}C{f(pol(tip+26, a))} {f(pt(t0, -.55))} {f(pt(t0))}" + "".join(f"C{f(pt(t0+i*st, g))} {f(pt(t0+(i+1)*st, -g))} {f(pt(t0+(i+1)*st))}" for i in range(n)) + f"C{f(pt(t0-2*b, .55))} {f(pol(tip+26, a))} {f(pol(tip, a))}Z")
    return disc(R), union(around(14, petal), around(14, lambda a: circle(*pol(390, a), 11), 180/14), groove(288, 14)), minus(disc(424), disc(288)), None

def letras(H, w, h, **k):
    r = k.pop("round", 0)
    def f(c):
        g = letter(c, H, w, h, **k); return place(soft(g, r) if r else g, c, H)
    return f

PIEZAS = {"Moneda": (moneda, "gambito", .57, CY), "Talla": (talla, "cantera", .645, CY), "Escudo": (escudo, "escaque", .56, CY+44)}
LETRAS = {"Casino": (casino, letras(350, 92, 76)), "Sello": (sello, letras(330, 78, 46, slab=40)),
          "Torno": (torno, letras(360, 104, 82, round=12)), "Roseton": (roseton, letras(330, 62, 52))}
INICIALES = {"EN": "KQRBNP", "ES": "RDTACP"}

def clara(sym, k=.962, e=3.2):
    """Irradiación: una figura clara sobre fondo oscuro parece mayor. En las fichas negras se reduce un poco
    y se recorta parejo su borde, lo que también ensancha los cortes interiores."""
    x0, y0, x1, y1 = sym.bounds
    return inset(move(sym, a=k, d=k, x=(x0+x1)/2*(1-k), y=(y0+y1)/2*(1-k)), e)

def conjunto(style):
    name, _, lang = style.partition(" ")
    if name in PIEZAS:
        cuerpo, base, s, cy = PIEZAS[name]; figs = {n: piece(base, n, s, cy) for n in NAMES}
        claras = {n: clara(figs[n]) for n in NAMES}
    else:
        cuerpo, f = LETRAS[name]; figs = claras = {n: f(c) for n, c in zip(NAMES, INICIALES[lang])}
    sil, line_, shade, tones = cuerpo(); rim, field = ring(sil, EDGE_W), inner(sil)
    cut = minus(line_, ring(sil, EDGE_W-1)) if line_ else None
    U = lambda *ps: union(*(p for p in ps if p is not None))
    out = {}
    for n in NAMES:
        cream = U(cut, claras[n])            # lo que va en marfil sobre la ficha negra
        out[n] = dict(white=U(rim, line_, figs[n]), black=minus(sil, cream), cream=cream,
                      body=field, sil=sil, shade=shade, tones=tones)
    return out
