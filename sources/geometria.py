"""Geometría común a todos los estilos. Unidades de fuente (em = 1000), y hacia arriba."""
import pathops
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

BOTTOM, TOP = -90, 910      # casilla de 1000 x 1000

def P(d):
    p = pathops.Path(); parse_path(d, p.getPen()); p.convertConicsToQuads(); return p

def op(a, b, o):
    r = pathops.op(a, b, o, fix_winding=True); r.convertConicsToQuads(); return r
def union(*ps):
    r = ps[0]
    for p in ps[1:]: r = op(r, p, pathops.PathOp.UNION)
    return r
def minus(a, b): return op(a, b, pathops.PathOp.DIFFERENCE)
def inter(a, b): return op(a, b, pathops.PathOp.INTERSECTION)

def stroked(p, w, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.ROUND_JOIN):
    q = pathops.Path(p); q.stroke(w, cap, join, 6); q.convertConicsToQuads()
    q.simplify(fix_winding=True); return q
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
def warp(p, f):
    """Aplica f(x) a las abscisas de todos los puntos, sin tocar las alturas."""
    q = pathops.Path(); pen = q.getPen()
    for verb, pts in p.segments:
        getattr(pen, verb)(*[(f(x), y) for x, y in pts])
    q.simplify(fix_winding=True); return q
def horse(d):
    """Caballo robusto: conserva la cabeza y ensancha cuello y grupa."""
    return warp(P(d), lambda x: 450 + 1.217*(x-450) + .000389*(x-450)**2)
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
    return inter(p, union(q, stroked(q, 2*r, join=pathops.LineJoin.MITER_JOIN)))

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
    bl = union(bl, minus(sil, opened(minus(minus(sil, bl), stroked(sil, 2*RIMW)), THIN)))
    return dict(white=wh, black=bl, body=body, sil=sil, shade=inter(sil, shade) if shade else None)
