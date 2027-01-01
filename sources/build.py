#!/usr/bin/env python3
"""Genera la colección Marfil en ../fonts (TTF y WOFF2)."""
import importlib
import multiprocessing
import os
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from geometria import *

VERSION = "2.020"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
ORDER = ["king", "queen", "rook", "bishop", "knight", "pawn"]
LETTER = dict(zip(ORDER, "KQRBNP"))
FIG = [f"w{LETTER[n]}" for n in ORDER] + [f"b{LETTER[n]}" for n in ORDER]
DIGITS = "one two three four five six seven eight".split()

# Paletas de color: relleno, tinta, casilla clara, casilla oscura
STYLES = ["Escaque", "Cantera", "Voluta", "Ebano", "Boj", "Adria", "Arce", "Olmo", "Tejo", "Corcel", "Brida", "Sillar", "Penacho",
          "Capitel", "Capitel EN", "Capitel ES"]     # ficha con piezas y con iniciales
TOKENS = ["Moneda", "Talla", "Escudo"] + [f"{n} {l}" for n in ("Casino", "Sello", "Torno", "Roseton") for l in ("EN", "ES")]
STYLES += TOKENS                                     # estas salen de estilos/fichas.py
# Paletas: relleno, tinta (contorno), casilla clara, casilla oscura, sombra de faceta (Cantera),
# cuerpo de las negras (algo más claro que su contorno), y cada paso de sombra y de brillo del degradado
_X = ["#00000006", "#FFFFFF0A", "#00000003", "#FFFFFF03"]
PALETTES = [("#FFFDF7", "#100F0E", "#F0DCBC", "#B98A5E", *_X),   # 0 madera
            ("#FFFFFF", "#0B120E", "#EDEFD8", "#7A9A62", *_X),   # 1 verde
            ("#FFFFFF", "#0A0F18", "#E3EAF2", "#7D9BBD", *_X),   # 2 azul
            ("#FFFFFF", "#0D0D0D", "#EBEBEB", "#A3A3A3", *_X)]   # 3 gris
FILL, INK, LIGHT, DARK, SHADOW, BODY, SOFTSHADOW, SOFTSHINE = range(8)
TOKENSHADOW = "#00000012"    # sombra del canto de las fichas
def rgba(c): return tuple(int((c + "FF")[i:i+2], 16)/255 for i in (1, 3, 5, 7))
K = 4                        # unidades de la fuente por unidad de dibujo (em = 4000)
STEPS = 14
TUCK = 14                    # cuánto se mete el relleno bajo el contorno
def slices(shape, piece, side, tinta=None):
    """Volumen: recortes de la pieza que se apilan con un color casi transparente.

    Imita en COLRv0 un degradado horizontal que va del centro de la pieza a su borde
    ("right": sombra de las blancas; "left": brillo de las negras). La otra mitad queda
    limpia. No se usa COLRv1 porque iOS dibuja rectángulos en lugar de las piezas.
    Con `tinta`, si skia no puede cortar la pieza ya calada, corta la silueta y la cala después.
    """
    x0, _, x1, _ = piece.bounds
    mid, half = (x0+x1)/2, (x1-x0)/2
    out = []
    for k in range(STEPS):
        d = half*k/STEPS
        corte = rect(mid+d, -200, 1100, 1000) if side == "right" else rect(-100, -200, mid-d, 1000)
        try: p = inter(shape, corte)
        except pathops.PathOpsError:
            if tinta is None: raise
            p = inter(inter(inner(piece), corte), tinta)
        out.append(p)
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
    if path is not None: path.draw(TransformPen(Cu2QuPen(pen, 1.0, reverse_direction=False), (K, 0, 0, K, 0, 0)))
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
  pos cursive @L <anchor 0 0> <anchor {SQ} 0>;
  pos cursive @D <anchor 0 0> <anchor {SQ} 0>;
  pos cursive [slash.l slash.d slash.n] <anchor 0 0> <anchor -{ROW} -{SQ}>;
}} curs;
"""

def build(style, board, color):
    name, _, variant = style.partition(" ")
    if style in TOKENS: S = importlib.import_module("estilos.fichas").conjunto(style)
    else: S = getattr(importlib.import_module("estilos." + name.lower()), "SET" + ("_" + variant if variant else ""))
    shadow = TOKENSHADOW if name == "Capitel" or style in TOKENS else None
    family = "Marfil " + style + (" Tablero" if board else "") + (" Color" if color else "")
    ps = family.replace(" ", "")
    G, adv, cmap, layers = {}, {}, {}, {}
    def add(name, path, width=1000, cp=()):
        G[name] = tt(path); adv[name] = width*K
        for c in cp: cmap[c] = name

    add(".notdef", minus(rect(100, 0, 900, 760), rect(146, 46, 854, 714)))
    add("space", None, 0 if board else 300, [0x20, 0xA0])
    add("vs15", None, 0, [0xFE0E])
    sq_dark = SQUARE if color else hatch()
    add("light", SQUARE if color else None, 1000, [0xE010])
    add("dark", sq_dark, 1000, [0xE011])
    if color: layers.update(light=[("light", LIGHT)], dark=[("dark", DARK)])

    sil = {n: S[n]["sil"] for n in ORDER}
    extra = []                                       # colores propios del estilo, detrás de los de la paleta
    def token(side):
        """Capas del cuerpo de una ficha. Son las mismas para las seis figuras, así que se guardan una sola vez."""
        s = S["king"]; b = s["sil"]; w = side == "w"
        if "t"+side in layers: return layers["t"+side]
        under = minus(b, stroked(b, 2*TUCK)) if w else s["body"]; out = []
        def put(k, p, c): add(f"t{side}.{k}", p); out.append((f"t{side}.{k}", c))
        if not w: put("sil", b, INK)
        put("under", under, FILL if w else BODY)
        for k, (p, c) in enumerate(s["tones"][side] if s["tones"] else ()):
            if c not in extra: extra.append(c)
            put(f"t{k}", p, 8+extra.index(c))
        for k, p in enumerate(slices(under, b, "right" if w else "left")): put(f"v{k}", p, SOFTSHADOW if w else SOFTSHINE)
        if w and s["shade"]: put("sh", inter(s["shade"], under), SHADOW)
        add("t"+side, b); layers["t"+side] = out
        return out
    for i, n in enumerate(ORDER): add("fill"+LETTER[n], sil[n], 1000, [0xE000+i])
    for i, g in enumerate(FIG):
        n = ORDER[i % 6]; ink = S[n]["white" if g[0] == "w" else "black"]
        shape = S[n].get("bsil", sil[n]) if g[0] == "b" else sil[n]      # bsil: silueta propia de la negra
        cps = [0x2654+i]
        if board: cps.append(ord(LETTER[n] if g[0] == "w" else LETTER[n].lower()))
        add(g, ink, 1000, cps)
        if color:
            if style not in TOKENS: add(g+".ink", ink)
            add(g+".l", ink, 1000, [0xE020+i]); add(g+".d", ink, 1000, [0xE030+i])
            if style in TOKENS:
                add(g+".fig", ink if g[0] == "w" else S[n]["cream"])
                layers[g] = top = token(g[0]) + [(g+".fig", INK if g[0] == "w" else FILL)]
                layers[g+".l"] = [("light", LIGHT)] + top
                layers[g+".d"] = [("dark", DARK)] + top
                continue
            # Degradado: las blancas se oscurecen hacia la derecha; las negras se aclaran hacia la
            # izquierda, sin tocar el contorno, que queda como la parte más oscura de la pieza.
            # El relleno se mete bajo la tinta y no llega al borde exterior: si coincidieran, asomaría
            # un hilo claro al suavizar los píxeles. En las negras solo sale por los cortes.
            under = minus(shape, stroked(shape, 2*TUCK))
            add(g+".fill", under if g[0] == "w" else union(under, minus(shape, ink)))
            sh, top = S[n]["shade"], [(g+".fill", FILL)]
            if g[0] == "w":
                for k, p in enumerate(slices(under, shape, "right")):
                    add(f"{g}.v{k}", p); top.append((f"{g}.v{k}", SOFTSHADOW))
                if sh: add(g+".sh", inter(sh, under)); top.append((g+".sh", SHADOW))
                top.append((g+".ink", INK))
            else:
                body = S[n]["body"]
                add(g+".body", body); top += [(g+".ink", INK), (g+".body", BODY)]
                for k, p in enumerate(slices(body, shape, "left", S[n]["black"])):
                    add(f"{g}.v{k}", p); top.append((f"{g}.v{k}", SOFTSHINE))
            layers[g] = top
            layers[g+".l"] = [("light", LIGHT)] + top
            layers[g+".d"] = [("dark", DARK)] + top
        else:
            halo = union(shape, stroked(shape, 72))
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
        fea = BOARD_FEA.format(SQ=1000*K, ROW=8000*K,
            B=" ".join(FIG+["empty"]), L=" ".join([g+".l" for g in FIG]+["light"]),
            D=" ".join([g+".d" for g in FIG]+["dark"]), DIG=" ".join(DIGITS), TAIL=" ".join(tail.values()),
            EXPAND=" ".join(f"sub {d} by {' '.join(['empty']*(i+1))};" for i, d in enumerate(DIGITS)),
            NEXT=" ".join(f"sub [slash.l slash.d slash.n] {' '.join([sq]*k)} [slash.l slash.d]' by slash.n;" for k in range(1, 9)))

    order = list(G)
    fb = FontBuilder(1000*K, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap, uvs=[(0x2654+i, 0xFE0E, None) for i in range(12)])
    fb.setupGlyf(G)
    gl = fb.font["glyf"]
    fb.setupHorizontalMetrics({g: (adv[g], getattr(gl[g], "xMin", 0) or 0) for g in order})
    asc, desc = (K*(TOP+40), K*(BOTTOM-7040)) if board else (K*TOP, K*BOTTOM)
    fb.setupHorizontalHeader(ascent=asc, descent=desc, lineGap=0)
    fb.setupNameTable(dict(
        copyright="Copyright 2026 Luis Capitanache (https://github.com/lcapitanache/open-chess-fonts)",
        designer="Luis Capitanache", description="Chess typeface by Luis Capitanache, made with Claude (Anthropic).",
        vendorURL="https://github.com/lcapitanache/open-chess-fonts",
        familyName=family, styleName="Regular", uniqueFontIdentifier=f"{VERSION};{ps}-Regular",
        fullName=family, psName=f"{ps}-Regular", version=f"Version {VERSION}",
        licenseDescription="This Font Software is licensed under the SIL Open Font License, Version 1.1. "
                           "This license is available with a FAQ at: https://openfontlicense.org",
        licenseInfoURL="https://openfontlicense.org"))
    fb.setupOS2(version=4, sTypoAscender=asc, sTypoDescender=desc, sTypoLineGap=0, usWinAscent=asc, usWinDescent=-desc,
                fsType=0, fsSelection=0x40 | 0x80, usWeightClass=400, sxHeight=512*K, sCapHeight=716*K, achVendID="NONE")
    fb.setupPost(underlinePosition=-80*K, underlineThickness=46*K)
    f = fb.font
    f["head"].fontRevision = float(VERSION)
    gasp = newTable("gasp"); gasp.version = 1; gasp.gaspRange = {0xFFFF: 0xF}; f["gasp"] = gasp
    if fea: addOpenTypeFeaturesFromString(f, fea)
    if color:
        f["COLR"] = buildCOLR(layers, version=0)
        f["CPAL"] = buildCPAL([[rgba(shadow if shadow and i == SHADOW else c) for i, c in enumerate(p)] + [rgba(c) for c in extra] for p in PALETTES])
    for d in ("ttf", "woff2"): os.makedirs(os.path.join(OUT, d), exist_ok=True)
    p = os.path.join(OUT, "ttf", f"{ps}-Regular.ttf"); f.save(p)
    w = TTFont(p); w.flavor = "woff2"; w.save(os.path.join(OUT, "woff2", f"{ps}-Regular.woff2"))
    print(family, len(order), "glifos", os.path.getsize(p), "bytes")

if __name__ == "__main__":
    with multiprocessing.Pool() as pool: pool.starmap(build, [(s, b, c) for s in __import__("sys").argv[1:] or STYLES for b in (0, 1) for c in (0, 1)], 1)
