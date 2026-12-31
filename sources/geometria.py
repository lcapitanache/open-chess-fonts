"""Geometría común a todos los estilos. Unidades de fuente (em = 1000), y hacia arriba."""
import pathops
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

BOTTOM, TOP = -120, 880      # casilla de 1000 x 1000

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
    q = pathops.Path(p); q.stroke(w, cap, join, 4); q.convertConicsToQuads()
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
def sym(d):
    """Pieza simétrica a partir de su mitad derecha (eje en x = 500)."""
    p = P(d); return union(p, move(p, a=-1, x=1000))
def ring(p, w, round=False):
    j = pathops.LineJoin.ROUND_JOIN if round else pathops.LineJoin.MITER_JOIN
    return inter(p, stroked(p, 2*w, join=j))

def compose(parts, cuts=(), solid=(), bcuts=(), wcuts=(), shade=None, fused=(), w=36, gap=26, round=False):
    """Compone una pieza apilando partes de atrás hacia delante.

    blanca: cada parte es un contorno que tapa lo que tiene detrás, más los cortes en tinta.
    negra:  cada parte es maciza y se separa de la anterior con un hueco; los cortes se vacían.
    solid:  partes que van llenas también en las blancas.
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
    for c in (*cuts, *bcuts): bl = minus(bl, c)
    return dict(white=wh, black=bl, sil=sil, shade=inter(sil, shade) if shade else None)
