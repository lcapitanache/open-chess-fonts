"""Alfiles con listones: la cabeza y el collar de cada juego, una falda corta y, en lugar de la base, un par de listones al pie.
Los listones tienen el mismo grosor en todos los juegos; cambian su curva, su cruce y sus puntas."""
import pathops
from geometria import *
from estilos.ebano import LB, W, area, blanca, contorno, rule
from estilos.perspectiva import perspectiva

GROSOR = 84
def _prueba(f, bien):
    """skia rellena o vacía a veces media figura; basta mover una parte unas décimas."""
    for d in (0, .06, -.06, .13, -.13, .25, -.25, .4, -.4):
        try:
            r = f(d)
            if bien(r): return r
        except pathops.PathOpsError: pass
    raise ValueError("operación rota")
def junta(a, b):
    t = lambda d: move(b, x=d, y=d)
    return _prueba(lambda d: union(a, t(d)), lambda r: abs(area(r)+area(inter(a, b))-area(a)-area(b)) < 130)
def quita(a, b): return _prueba(lambda d: minus(a, move(b, x=d, y=d)), lambda r: abs(area(r)+area(inter(a, b))-area(a)) < 130)

def espejo(p): return move(p, a=-1, x=1000)
def liston(ps, corte=None, w=GROSOR):
    """Listón derecho, del nudo a la punta; corte: recorte de la punta. Un tercer valor en un punto lo hace esquina."""
    p = stroked(P(curva(ps)), w, join=pathops.LineJoin.MITER_JOIN); return minus(p, corte) if corte else p
def falda(a, b, y):
    """Del pie (semiancho b) al cuello (semiancho a, altura y)."""
    return sym(f"M499 112L{500+b} 112C{500+b-16} 158 {500+a+8} 176 {500+a} {y}L499 {y}Z")
def alfil(partes, listones, perfil, a=104, b=160, y=250, white=(), black=(), rules=(), bola=None, roce=(18, 18), nudo=True):
    """partes: collares y mitra, de atrás hacia delante. listones: de atrás hacia delante. bola: remate del color contrario."""
    r = blanca([falda(a, b, y), *partes], cuts=white, roce=roce, neto=True)
    lines = union(*black, *(rule(*z) for z in rules), rule(150, b-54))
    if bola:
        x, v, R = bola; r["white"] = union(r["white"], circle(x, v, R-4)); lines = union(lines, circle(x, v, R-19))
    n = minus(r["sil"], lines); r = dict(r, black=n, body=minus(inner(r["sil"]), lines)); r.pop("open")
    r = perspectiva({0: r}, {0: perfil})[0]
    if nudo: listones = [union(*listones, rect(434, 66, 566, 140))]
    s = listones[0]; o = contorno(s, W)
    for p in listones[1:]: o = junta(quita(o, p), contorno(p, W)); s = junta(s, p)
    if nudo: o = junta(contorno(s, W), inter(s, line("M500 0L500 200", W)))      # las dos mitades se separan con una sola línea
    f = r["sil"]; libre = quita(s, f); sil = junta(s, f)
    negro = junta(r["black"], s) if not list(inter(s, minus(f, r["black"])).segments) else junta(r["black"], libre)
    return dict(r, sil=sil, white=junta(r["white"], quita(o, f)), black=negro, open=negro, body=junta(r["body"], quita(inner(s), f)))
