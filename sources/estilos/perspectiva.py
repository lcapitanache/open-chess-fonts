"""Perspectiva ligera para los juegos torneados: los discos se ven un poco desde arriba."""
import math
import pathops
from fontTools.pens.basePen import decomposeQuadraticSegment

def suave(t, y):
    """Valor a la altura y de una tabla de pares (altura, valor), con transiciones suaves."""
    if y <= t[0][0]: return t[0][1]
    for (a, u), (b, v) in zip(t, t[1:]):
        if y <= b: z = (y-a)/(b-a); return u + (v-u)*z*z*(3-2*z)
    return t[-1][1]
def curvar(p, f):
    """Cada punto sube f(x, y)·x², con x medida desde el eje: las rectas horizontales quedan como arcos."""
    r = pathops.Path(); pen = r.getPen(); u = ini = None
    def punto(c, t):
        while len(c) > 1: c = [tuple(a[k]+(b[k]-a[k])*t for k in (0, 1)) for a, b in zip(c, c[1:])]
        x, y = c[0]; return x, y + f(x, y)*(x-500)**2
    def tramo(*c):
        n = max(2 if len(c) > 3 else 1, math.ceil(math.dist(c[0], c[-1])/50))
        for i in range(n):
            a, m, b = (punto(c, (i+h)/n) for h in (0, .5, 1))
            pen.qCurveTo(tuple(2*m[k]-(a[k]+b[k])/2 for k in (0, 1)), b)
    for o, ps in p.segments:
        if o == "moveTo": u = ini = ps[0]; pen.moveTo(punto(ps, 0))
        elif o == "lineTo": tramo(u, ps[0]); u = ps[0]
        elif o == "curveTo": tramo(u, *ps); u = ps[-1]
        elif o == "qCurveTo":
            for c, b in decomposeQuadraticSegment(ps): tramo(u, c, b); u = b
        else:
            if math.dist(u, ini) > .01: tramo(u, ini)
            pen.closePath()
    return r
def perspectiva(juego, perfil):
    """perfil da, por pieza, el semiancho a cada altura y la fuerza de la curva (las cabezas redondas no se curvan).
    Un disco de semiancho h baja .085·h en el centro. Un tercer dato, (altura del centro, radio), deja intacta una cabeza esférica."""
    def pieza(n, g):
        h, k, *bola = perfil[n]
        def f(x, y):
            v = .085*suave(k, y)/suave(h, y)
            for c, r in bola: v *= suave(((r+1, 0), (r+26, 1)), math.hypot(x-500, y-c))
            return v
        return {a: curvar(b, f) if b is not None else b for a, b in g.items()}
    return {n: pieza(n, g) for n, g in juego.items()}
