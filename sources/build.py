#!/usr/bin/env python3
"""Genera la colección Trebejos en ../fonts (TTF y WOFF2)."""
import importlib
import os
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from geometria import *

VERSION = "1.001"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
ORDER = ["king", "queen", "rook", "bishop", "knight", "pawn"]
LETTER = dict(zip(ORDER, "KQRBNP"))
FIG = [f"w{LETTER[n]}" for n in ORDER] + [f"b{LETTER[n]}" for n in ORDER]
DIGITS = "one two three four five six seven eight".split()

# Paletas de color: relleno, tinta, casilla clara, casilla oscura
STYLES = ["Escaque", "Gambito", "Relieve", "Cantera", "Blitz"]
# Paletas: relleno, tinta, casilla clara, casilla oscura, sombra, brillo,
# y cada paso de sombra y de brillo del volumen de Relieve
_X = ["#00000038", "#FFFFFF3C", "#00000005", "#FFFFFF05"]
PALETTES = [("#FFFDF7", "#1D1B1A", "#F0DCBC", "#B98A5E", *_X),   # 0 madera
            ("#FFFFFF", "#16201A", "#EDEFD8", "#7A9A62", *_X),   # 1 verde
            ("#FFFFFF", "#141C28", "#E3EAF2", "#7D9BBD", *_X),   # 2 azul
            ("#FFFFFF", "#1A1A1A", "#EBEBEB", "#A3A3A3", *_X)]   # 3 gris
FILL, INK, LIGHT, DARK, SHADOW, SHINE, SOFTSHADOW, SOFTSHINE = range(8)
def rgba(c): return tuple(int((c + "FF")[i:i+2], 16)/255 for i in (1, 3, 5, 7))
STEPS = 14
def slices(shape, side):
    """Volumen de Relieve: recortes de la pieza que se apilan con un color casi transparente.

    Imita un degradado horizontal en COLRv0. No se usa COLRv1 porque iOS dibuja
    rectángulos en lugar de las piezas.
    """
    out = []
    for k in range(STEPS):
        x = 250 + 500*k/STEPS
        band = rect(x, -200, 1100, 1000) if side == "right" else rect(-100, -200, 1000-x, 1000)
        out.append(inter(shape, band))
    return out

SQUARE = rect(0, BOTTOM, 1000, TOP)
def hatch():
    n, w = 7, 34
    s = 1000 / n
    return inter(SQUARE, union(*[line(f"M{i*s-1100} {BOTTOM-100}L{i*s+100} {TOP+220}", w) for i in range(1, 2*n+1)]))
def frame(w=34):
    y = BOTTOM - 7000
    return minus(rect(-8000-w, y-w, w, TOP+w), rect(-8000, y, 0, TOP))

def tt(path):
    pen = TTGlyphPen(None)
    if path is not None: path.draw(Cu2QuPen(pen, 1.0, reverse_direction=False))
    return pen.glyph()

BOARD_FEA = """
languagesystem DFLT dflt; languagesystem latn dflt;
@B = [{B}]; @L = [{L}]; @D = [{D}]; @DIG = [{DIG}];
@ANY = [@B @DIG slash {TAIL}];

# 1. Todo lo que sigue al primer espacio del FEN (turno, enroques...) se oculta.
lookup HIDE {{ sub [space hidden] [@ANY space]' by hidden; }} HIDE;
# 2. Cada cifra pasa a ser ese numero de casillas vacias.
lookup EXPAND {{ {EXPAND} }} EXPAND;
feature ccmp {{ lookup HIDE; lookup EXPAND; }} ccmp;

# ss01: la primera casilla es oscura (para escribir filas sueltas).
lookup FIRSTDARK {{ ignore sub [@B @D slash] @B'; sub @B' by @D; }} FIRSTDARK;
feature ss01 {{ lookup FIRSTDARK; }} ss01;

# 3. Alternancia de color. Tras una barra se repite el color de la casilla anterior.
lookup TODARK {{ sub @B by @D; }} TODARK;
lookup TOLIGHT {{ sub @B by @L; }} TOLIGHT;
lookup SAFTERL {{ sub slash by slash.l; }} SAFTERL;
lookup SAFTERD {{ sub slash by slash.d; }} SAFTERD;
lookup ALTERNATE {{
  sub @L slash' lookup SAFTERL;
  sub @D slash' lookup SAFTERD;
  sub [@L slash.d] @B' lookup TODARK;
  sub @B' lookup TOLIGHT;
}} ALTERNATE;
# 4. Solo la primera barra dibuja el marco.
lookup NEXT {{ {NEXT} }} NEXT;
feature calt {{ lookup ALTERNATE; lookup NEXT; }} calt;

# 5. Cada barra retrocede ocho casillas y baja una.
feature curs {{
  pos cursive @L <anchor 0 0> <anchor 1000 0>;
  pos cursive @D <anchor 0 0> <anchor 1000 0>;
  pos cursive [slash.l slash.d slash.n] <anchor 0 0> <anchor -8000 -1000>;
}} curs;
"""

def build(style, board, color):
    S = importlib.import_module("estilos." + style.lower()).SET
    family = "Trebejos " + style + (" Tablero" if board else "") + (" Color" if color else "")
    ps = family.replace(" ", "")
    G, adv, cmap, layers = {}, {}, {}, {}
    def add(name, path, width=1000, cp=()):
        G[name] = tt(path); adv[name] = width
        for c in cp: cmap[c] = name

    add(".notdef", minus(rect(100, 0, 900, 760), rect(146, 46, 854, 714)))
    add("space", None, 0 if board else 300, [0x20, 0xA0])
    add("vs15", None, 0, [0xFE0E])
    sq_dark = SQUARE if color else hatch()
    add("light", SQUARE if color else None, 1000, [0xE010])
    add("dark", sq_dark, 1000, [0xE011])
    if color: layers.update(light=[("light", LIGHT)], dark=[("dark", DARK)])

    sil = {n: S[n]["sil"] for n in ORDER}
    for i, n in enumerate(ORDER): add("fill"+LETTER[n], sil[n], 1000, [0xE000+i])
    for i, g in enumerate(FIG):
        n = ORDER[i % 6]; ink = S[n]["white" if g[0] == "w" else "black"]
        cps = [0x2654+i]
        if board: cps.append(ord(LETTER[n] if g[0] == "w" else LETTER[n].lower()))
        dx, width = 0, 1000
        if style == "Blitz" and not board:      # notación en línea: ancho proporcional
            x0, _, x1, _ = sil[n].bounds
            dx, width = 50 - x0, round(x1 - x0) + 100
        add(g, move(ink, x=dx) if dx else ink, width, cps)
        fill = "fill"+LETTER[n]
        if color:
            add(g+".ink", ink)
            add(g+".l", ink, 1000, [0xE020+i]); add(g+".d", ink, 1000, [0xE030+i])
            grad, sh = style == "Relieve", S[n]["shade"]
            top = [(fill, FILL)]
            vol = []
            if grad:
                w = g[0] == "w"
                for k, p in enumerate(slices(sil[n] if w else ink, "right" if w else "left")):
                    add(f"{g}.v{k}", p); vol.append((f"{g}.v{k}", SOFTSHADOW if w else SOFTSHINE))
                if w: top += vol
            if sh and g[0] == "w":
                add(g+".sh", sh); top.append((g+".sh", SHADOW))
            top.append((g+".ink", INK))
            if g[0] == "b": top += vol
            if sh and g[0] == "b":
                add(g+".sh", minus(ink, sh)); top.append((g+".sh", SHINE))
            layers[g] = top
            if dx:
                add(g+".pfill", move(sil[n], x=dx)); add(g+".pink", move(ink, x=dx))
                layers[g] = [(g+".pfill", FILL), (g+".pink", INK)]
            layers[g+".l"] = [("light", LIGHT)] + top
            layers[g+".d"] = [("dark", DARK)] + top
        else:
            halo = union(sil[n], stroked(sil[n], 72))
            add(g+".l", ink, 1000, [0xE020+i])
            add(g+".d", union(minus(sq_dark, halo), ink), 1000, [0xE030+i])

    fea = None
    if board:
        add("empty", None)
        for i, d in enumerate(DIGITS): add(d, None, 1000*(i+1), [0x31+i])
        add("slash", None, 0, [0x2F])
        fr = None if color else frame()
        add("slash.l", fr, 0); add("slash.d", fr, 0); add("slash.n", None, 0)
        add("hidden", None, 0)
        # caracteres que solo aparecen en la cola de un FEN
        tail = {c: f"t{ord(c)}" for c in "wacdefgh-09"}
        for c, g in tail.items(): add(g, None, 0, [ord(c)])
        sq = "[@L @D]"
        fea = BOARD_FEA.format(
            B=" ".join(FIG+["empty"]), L=" ".join([g+".l" for g in FIG]+["light"]),
            D=" ".join([g+".d" for g in FIG]+["dark"]), DIG=" ".join(DIGITS), TAIL=" ".join(tail.values()),
            EXPAND=" ".join(f"sub {d} by {' '.join(['empty']*(i+1))};" for i, d in enumerate(DIGITS)),
            NEXT=" ".join(f"sub [slash.l slash.d slash.n] {' '.join([sq]*k)} [slash.l slash.d]' by slash.n;" for k in range(1, 9)))

    order = list(G)
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap, uvs=[(0x2654+i, 0xFE0E, None) for i in range(12)])
    fb.setupGlyf(G)
    gl = fb.font["glyf"]
    fb.setupHorizontalMetrics({g: (adv[g], getattr(gl[g], "xMin", 0) or 0) for g in order})
    asc, desc = (TOP+40, BOTTOM-7040) if board else (TOP, BOTTOM)
    fb.setupHorizontalHeader(ascent=asc, descent=desc, lineGap=0)
    fb.setupNameTable(dict(
        copyright="Copyright 2026 Luis Capitanache (https://github.com/lcapitanache/open-chess-fonts)",
        designer="Luis Capitanache", description="Tipografía de ajedrez de Luis Capitanache, hecha con Claude (Anthropic).",
        vendorURL="https://github.com/lcapitanache/open-chess-fonts",
        familyName=family, styleName="Regular", uniqueFontIdentifier=f"{VERSION};{ps}-Regular",
        fullName=family, psName=f"{ps}-Regular", version=f"Version {VERSION}",
        licenseDescription="This Font Software is licensed under the SIL Open Font License, Version 1.1. "
                           "This license is available with a FAQ at: https://openfontlicense.org",
        licenseInfoURL="https://openfontlicense.org"))
    fb.setupOS2(version=4, sTypoAscender=asc, sTypoDescender=desc, sTypoLineGap=0, usWinAscent=asc, usWinDescent=-desc,
                fsType=0, fsSelection=0x40 | 0x80, usWeightClass=400, sxHeight=512, sCapHeight=716, achVendID="NONE")
    fb.setupPost(underlinePosition=-80, underlineThickness=46)
    f = fb.font
    f["head"].fontRevision = float(VERSION)
    gasp = newTable("gasp"); gasp.version = 1; gasp.gaspRange = {0xFFFF: 0xF}; f["gasp"] = gasp
    if fea: addOpenTypeFeaturesFromString(f, fea)
    if color:
        f["COLR"] = buildCOLR(layers, version=0)
        f["CPAL"] = buildCPAL([[rgba(c) for c in p] for p in PALETTES])
    for d in ("ttf", "woff2"): os.makedirs(os.path.join(OUT, d), exist_ok=True)
    p = os.path.join(OUT, "ttf", f"{ps}-Regular.ttf"); f.save(p)
    w = TTFont(p); w.flavor = "woff2"; w.save(os.path.join(OUT, "woff2", f"{ps}-Regular.woff2"))
    print(family, len(order), "glifos", os.path.getsize(p), "bytes")

for s in STYLES:
    for b in (0, 1):
        for c in (0, 1): build(s, b, c)
