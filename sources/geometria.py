"""Geometría común a todos los estilos. Unidades de dibujo (casilla = 1000), y hacia arriba."""
import math
import pathops
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

BOTTOM, TOP = -90, 910      # casilla de 1000 x 1000
FINE, TOL = 16, .02         # los trazos se calculan ampliados para que las curvas salgan limpias

def P(d):
    p = pathops.Path(); parse_path(d, p.getPen()); p.convertConicsToQuads(TOL); return p

def redondeado(p, k):
    r = pathops.Path(); pen = r.getPen()
    for o, ps in p.segments: getattr(pen, o)(*(tuple(round(v*k)/k for v in q) for q in ps))
    return r
def op(a, b, o):
    for k in (0, 8, 4, 2):          # skia falla con algunas curvas casi coincidentes: se repite con los puntos redondeados a 1/k
        try: r = pathops.op(*((redondeado(a, k), redondeado(b, k)) if k else (a, b)), o, fix_winding=True); break
        except pathops.PathOpsError as e: error = e
    else: raise error
    r.convertConicsToQuads(TOL); return r
def union(*ps):
    r = ps[0]
    for p in ps[1:]: r = op(r, p, pathops.PathOp.UNION)
    return r
def minus(a, b): return op(a, b, pathops.PathOp.DIFFERENCE)
def inter(a, b): return op(a, b, pathops.PathOp.INTERSECTION)

def scaled(p, k):
    r = pathops.Path(); p.draw(TransformPen(r.getPen(), (k, 0, 0, k, 0, 0))); return r
def stroked(p, w, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.ROUND_JOIN, limit=6):
    q = scaled(p, FINE); q.stroke(w*FINE, cap, join, limit); q.convertConicsToQuads()
    q = scaled(q, 1/FINE); q.simplify(fix_winding=True); return q
def line(d, w=34, round=False):
    return stroked(P(d), w, pathops.LineCap.ROUND_CAP if round else pathops.LineCap.BUTT_CAP)

def rect(x0, y0, x1, y1, r=0):
    if not r: return P(f"M{x0} {y0}L{x1} {y0}L{x1} {y1}L{x0} {y1}Z")
    k = r * .4477
    return P(f"M{x0+r} {y0}L{x1-r} {y0}C{x1-k} {y0} {x1} {y0+k} {x1} {y0+r}L{x1} {y1-r}"
             f"C{x1} {y1-k} {x1-k} {y1} {x1-r} {y1}L{x0+r} {y1}C{x0+k} {y1} {x0} {y1-k} {x0} {y1-r}"
             f"L{x0} {y0+r}C{x0} {y0+k} {x0+k} {y0} {x0+r} {y0}Z")
def circle(x, y, r):
    k = r * .5523
    return P(f"M{x-r} {y}C{x-r} {y-k} {x-k} {y-r} {x} {y-r}C{x+k} {y-r} {x+r} {y-k} {x+r} {y}"
             f"C{x+r} {y+k} {x+k} {y+r} {x} {y+r}C{x-k} {y+r} {x-r} {y+k} {x-r} {y}Z")

def move(p, a=1, b=0, c=0, d=1, x=0, y=0):
    r = pathops.Path(); p.draw(TransformPen(r.getPen(), (a, b, c, d, x, y)))
    r.simplify(fix_winding=True); return r
def drop(x, y, r, tx, ty):
    """Gota: círculo con punta en (tx, ty). Fosa nasal de los caballos."""
    a, d = math.atan2(ty-y, tx-x), math.hypot(tx-x, ty-y); b = math.acos(r/d)
    (x1, y1), (x2, y2) = [(x+r*math.cos(a+s*b), y+r*math.sin(a+s*b)) for s in (1, -1)]
    return union(circle(x, y, r), P(f"M{x1:.1f} {y1:.1f}L{tx} {ty}L{x2:.1f} {y2:.1f}Z"))
def taper(c, t0, t1, w0, w1):
    """Tramo t0..t1 de la curva c (cuatro puntos) como trazo que pasa del ancho w0 al w1, con punta redonda."""
    def blossom(*t):
        q = c
        for u in t: q = [(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u) for a, b in zip(q, q[1:])]
        return q[0]
    p = [blossom(t0, t0, t0), blossom(t0, t0, t1), blossom(t0, t1, t1), blossom(t1, t1, t1)]
    def normal(a, b):
        d = math.hypot(b[0]-a[0], b[1]-a[1]); return -(b[1]-a[1])/d, (b[0]-a[0])/d
    ns = [normal(p[0], p[1])]*2 + [normal(p[2], p[3])]*2
    side = [[(x+s*n[0]*(w0+(w1-w0)*i/3)/2, y+s*n[1]*(w0+(w1-w0)*i/3)/2) for i, ((x, y), n) in enumerate(zip(p, ns))]
            for s in (1, -1)]
    f = lambda q: " ".join(f"{x:.2f} {y:.2f}" for x, y in q)
    return union(P(f"M{f(side[0][:1])}C{f(side[0][1:])}L{f(side[1][3:])}C{f(side[1][2::-1])}Z"), circle(*p[3], w1/2))
def sym(d, k=1):
    """Pieza simétrica a partir de su mitad derecha (eje en x = 500); k la ensancha."""
    p = P(d)
    if k != 1: p = move(p, a=k, x=500*(1-k))
    return union(p, move(p, a=-1, x=1000))
def ring(p, w, round=False):
    j = pathops.LineJoin.ROUND_JOIN if round else pathops.LineJoin.MITER_JOIN
    return inter(p, stroked(p, 2*w, join=j))

EDGE, MIN = 20, 7           # contorno oscuro de las negras; semiancho mínimo del cuerpo que encierra
def inner(p):
    """Interior de la pieza negra, sin su contorno. Descarta las tiras demasiado finas."""
    q = minus(p, stroked(p, 2*(EDGE+MIN)))
    return union(q, stroked(q, 2*MIN))

RIMW, THIN = 26, 5          # contorno que cierra los blancos en el perfil; semiancho mínimo de un blanco
def opened(p, r):
    """Quita de una forma lo que mide menos de 2r de ancho."""
    q = minus(p, stroked(p, 2*r))
    # crece .4 de más: si los bordes coincidieran justo, la intersección fallaría
    return inter(p, union(q, stroked(q, 2*r+.8, join=pathops.LineJoin.MITER_JOIN, limit=16)))

def compose(parts, cuts=(), solid=(), bcuts=(), wcuts=(), marks=(), shade=None, fused=(), w=36, gap=26, round=False):
    """Compone una pieza apilando partes de atrás hacia delante.

    blanca: cada parte es un contorno que tapa lo que tiene detrás, más los cortes en tinta.
    negra:  cada parte es maciza y se separa de la anterior con un hueco; los cortes se vacían.
            Ningún blanco llega al perfil: el contorno negro rodea toda la pieza.
    solid:  partes que van llenas también en las blancas.
    wcuts, bcuts: cortes solo de las blancas o solo de las negras; marks: adornos solo de las negras.
    body:   (resultado) interior de la negra, sin el contorno.
    round:  redondea los rincones interiores del contorno blanco.
    fused:  como solid, pero sin hueco en las negras.
    shade:  zona en sombra (solo en las versiones de color).
    """
    sil = union(*parts, *solid, *fused)
    wh = bl = None
    for i, p in enumerate(list(parts) + list(solid)):
        r = ring(p, w, round) if i < len(parts) else p
        wh = r if wh is None else union(minus(wh, p), r)
        bl = p if bl is None else union(minus(bl, union(p, stroked(p, 2*gap))) if gap else bl, p)
    for p in fused: wh, bl = union(wh, p), union(bl, p)
    for c in (*cuts, *wcuts): wh = union(wh, inter(sil, c))
    for c in bcuts: bl = minus(bl, c)
    body = inner(bl)                # se calcula antes de los adornos, que no llevan borde propio
    for c in (*cuts, *marks): bl, body = minus(bl, c), minus(body, c)
    abierta = bl                    # sin el filo que cierra los cortes en el perfil: la usan las fichas
    bl = union(bl, minus(sil, opened(minus(minus(sil, bl), stroked(sil, 2*RIMW)), THIN)))
    return dict(white=wh, black=bl, open=abierta, tips=union(*fused) if fused else None, body=body, sil=sil, shade=inter(sil, shade) if shade else None)

def inset(p, d): return minus(p, stroked(p, 2*d))
def clara(sym, k=.962, e=3.2):
    """Irradiación: una figura clara sobre fondo oscuro parece mayor. En las fichas negras se reduce un poco
    y se recorta parejo su borde, lo que también ensancha los cortes interiores."""
    x0, y0, x1, y1 = sym.bounds
    return inset(move(sym, a=k, d=k, x=(x0+x1)/2*(1-k), y=(y0+y1)/2*(1-k)), e)


# --- Calco: curvas que pasan por puntos tomados de un modelo ---------------------------------------------------
def _tramos(ps):
    """Tramos de Bézier que pasan por los puntos; un punto con tercer valor es esquina."""
    def tangente(i):
        if len(ps[i]) > 2 or i in (0, len(ps)-1): return None
        x, y = ps[i+1][0]-ps[i-1][0], ps[i+1][1]-ps[i-1][1]; h = math.hypot(x, y)
        return x/h, y/h
    for i in range(len(ps)-1):
        a, b = ps[i][:2], ps[i+1][:2]; L = math.dist(a, b)/3; s, t = tangente(i), tangente(i+1)
        c = (a[0]+s[0]*L, a[1]+s[1]*L) if s else None
        e = (b[0]-t[0]*L, b[1]-t[1]*L) if t else None
        c = c or tuple((2*u+v)/3 for u, v in zip(a, e or b))
        e = e or tuple((2*u+v)/3 for u, v in zip(b, c))
        yield a, c, e, b
def curva(ps):
    """El calco, como trazo SVG."""
    return f"M{ps[0][0]:.1f} {ps[0][1]:.1f}" + "".join(
        "C" + " ".join(f"{x:.1f} {y:.1f}" for x, y in t[1:]) for t in _tramos(ps))
def puntos(ps, n=20):
    """El calco, como lista densa de puntos."""
    o = [tuple(ps[0][:2])]
    for t in _tramos(ps):
        for k in range(1, n+1):
            u = k/n; c = ((1-u)**3, 3*u*(1-u)**2, 3*u*u*(1-u), u**3)
            o.append(tuple(sum(w*p[i] for w, p in zip(c, t)) for i in (0, 1)))
    return o
def agranda(y0, y1, kx, ky):
    """Amplía una cabeza: lo que estaba a la altura y0 pasa a y1. Devuelve la función para formas y la de líneas, que conservan su grosor."""
    t = dict(a=kx, d=ky, x=500*(1-kx), y=y1-y0*ky)
    def linea(d, w, round=False):
        r = pathops.Path(); P(d).draw(TransformPen(r.getPen(), (kx, 0, 0, ky, t["x"], t["y"])))
        return stroked(r, w, pathops.LineCap.ROUND_CAP if round else pathops.LineCap.BUTT_CAP)
    return lambda p: move(p, **t), linea
