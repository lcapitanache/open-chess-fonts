#!/usr/bin/env python3
"""Control de calidad del dibujo sobre las fuentes ya generadas. Requiere Pillow y numpy. Ejecutar después de build.py.

Mide lo que se puede medir de la lista de CALIDAD.md; lo demás lo juzga el revisor. Uso: calidad.py [Estilo …]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont
TTF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "ttf")
ESTILOS = ["Ebano", "Boj", "Adria", "Arce", "Olmo", "Tejo", "Corcel", "Brida", "Sillar", "Penacho"]     # los de la línea de 29 unidades
W = 29                                       # grosor del contorno y de las uniones
MACIZAS = {("Adria", "B"), ("Adria", "K")}                   # remate del color contrario, a propósito
CUPULAS = {"Corcel"}                         # peón sin cabeza esférica
total = lambda m: int(m.sum())
def maxi(m, n, k=None):
    """Engorda la figura con un rectángulo de n de ancho y k de alto (sin k, un cuadrado)."""
    for n in (n, k or n):
        c = np.cumsum(np.pad(m, ((0, 0), (n//2+1, n//2))), 1, dtype=np.int32); m = ((c[:, n:]-c[:, :-n]) > 0).T
    return m
mini = lambda m, n, k=None: ~maxi(~m, n, k)
def glifo(f, c):
    """Un píxel por unidad; verdadero donde hay tinta."""
    m = Image.new("L", (1100, 1100), 0); ImageDraw.Draw(m).text((50, 950), c, 255, f, anchor="ls")
    return np.asarray(m) > 128
def sitio(m):
    """Coordenadas de la fuente donde está el defecto, para encontrarlo."""
    y, x = np.argwhere(m)[0]; return f"x {x-50}, y {950-y}, {total(m)} px"
def fuera(m, r=None):
    """Lo que queda fuera de la figura: se extiende desde el borde (o desde r) por tramos libres, en filas y columnas."""
    if r is None: r = np.zeros_like(m); r[0] = True
    n = -1; lado = m.shape[0]
    while n != (n := total(r)):
        for _ in "xy":
            t = np.cumsum(m, 1) + np.arange(lado)[:, None]*(lado+1)
            r = ((np.bincount(t.ravel(), (r & ~m).ravel()) > 0)[t] & ~m).T; m = m.T
    return r
def tramos(c, y0=35, y1=480):
    """Alturas de las líneas que cruza el eje de la pieza, por debajo de la cabeza."""
    y = 950-np.flatnonzero(np.diff(np.pad(c, 1).astype(int))); m = [(a+b)/2 for a, b in zip(y[::2], y[1::2])]
    return [v for v in m if y0 < v < y1]
def huecos_eje(k, ext, c=550): return (~k & ~ext)[:, c]
def redonda(a):
    """Mayor desvío, en unidades, entre la cabeza del peón y su círculo, hasta 35° por debajo del centro."""
    y0 = int(np.argmax(a.any(1))); an = a[y0:y0+340].sum(1)
    h = next(i for i in range(60, 300) if an[i+1:i+50].max() <= an[i]); r = an[h]/2
    cy = y0 + r
    filas = np.arange(y0+12, int(cy+r*.58)); cuerda = 2*np.sqrt(np.maximum(0, r*r-(filas+.5-cy)**2))
    return float(np.abs(a[filas].sum(1)-cuerda).max()/2)
def revisa(e):
    f = ImageFont.truetype(f"{TTF}/Marfil{e}-Regular.ttf", 1000); mal = []
    for i, n in enumerate("KQRBNP"):
        b, k = glifo(f, chr(0x2654+i)), glifo(f, chr(0x265A+i))
        def nota(t, v): mal.append(f"{e} {n}: {t} ({v})")
        sb = ~fuera(b); ext = fuera(k)
        if n != "N":
            v = total(b & ~maxi(mini(b, 7), 9))
            if v > 60: nota("restos de línea fina en la blanca", v)
            v = mini(mini(maxi(b, 9), 11) & ~b, 25, 1)       # solo las largas: los rincones no cuentan
            if total(v) > 30: nota("líneas empalmadas o rendijas en la blanca", sitio(v))
            v = total(mini(b, 47))
            if v > 0 and (e, n) not in MACIZAS: nota("mancha negra en la blanca", v)
        h = ~b & sb; v = h & ~fuera(~h, mini(h, 5))
        if total(v) > 3: nota("hueco diminuto cerrado en la blanca", sitio(v))
        if n != "N":
            y0 = 160 if n == "B" else 35          # bajo el alfil, los listones; no son líneas del torneado
            v, u = tramos(b[:, 550], y0), tramos((~k & ~ext)[:, 550], y0)
            w = 99
            for c in (500, 520, 580, 600):      # a los dos lados del eje, no solo en él
                x = 950-np.flatnonzero(np.diff(np.pad(huecos_eje(k, ext, c), 1).astype(int)))
                w = min([w, *(a-b for a, b in zip(x[1::2], x[2::2]) if b < 425 and a > 35)])
            if w < 22: nota("dos líneas de la negra demasiado juntas", int(w))
            if any(s < 425 and min([abs(s-t) for t in d] or [99]) > 30 for o, d in ((v, u), (u, v)) for s in o): nota("la blanca y la negra no llevan las mismas líneas", f"blanca {[round(s) for s in v]}, negra {[round(s) for s in u]}")
        if n in "KQRP":
            for q, t in ((b, "blanca"), (k, "negra")):
                v = total(mini(q ^ q[:, ::-1], 5))
                if v > 20: nota(f"la {t} no es simétrica", v)
        huecos = ~k & ~ext
        fino, punta = huecos & ~maxi(mini(huecos, 3), 3), np.zeros_like(k)
        for _ in range(4): punta = fino & maxi(ext | punta, 3)        # fondo de una ranura aguda: píxeles que tocan el exterior solo en diagonal
        v = maxi(huecos & ~punta, 13) & ext
        if v.any(): nota("línea de la negra pegada al borde", sitio(v))
        if n == "P" and e not in CUPULAS:
            for q, t in ((sb, "blanca"), (~ext, "negra")):
                v = redonda(q)
                if v > 2: nota(f"cabeza del peón sin redondear en la {t}", round(v, 1))
            h = huecos; y = int(np.argmax(h.any(1))); c = int(np.argmax(h[:, 550]))
            if c-y < 9: nota("la línea bajo la cabeza del peón negro no sigue su curva", c-y)
    return mal
if __name__ == "__main__":
    with ProcessPoolExecutor() as p: mal = sum(p.map(revisa, sys.argv[1:] or ESTILOS), [])
    print("\n".join(mal) or "Calidad: sin defectos medibles"); sys.exit(bool(mal))
