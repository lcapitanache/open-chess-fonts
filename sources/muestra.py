#!/usr/bin/env python3
"""Genera ../muestra.pdf, vectorial y bilingüe, ../portada.png, su primera página,
y ../piezas.svg, las 12 piezas para el README (GitHub no usa fuentes propias). Ejecutar después de build.py.

Requiere Chromium (variable CHROMIUM) y pdftoppm."""
import os, pathlib, subprocess, tempfile
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from demo import P, F, I, S, T, W, B, name
R = pathlib.Path(__file__).resolve().parent.parent
E, N = T["en"], T["es"]
FENS = dict(
 Escaque="r1bqkbnr/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R",
 Gambito="rnbqkbnr/pppp1ppp/8/8/4Pp2/8/PPPP2PP/RNBQKBNR",
 Relieve="rnbqkb1r/pp2pppp/3p1n2/8/3NP3/2N5/PPP2PPP/R1BQKB1R",
 Cantera="rnbqk2r/ppp1ppbp/3p1np1/8/2PPP3/2N5/PP3PPP/R1BQKBNR",
 Voluta="r1bq1rk1/2p1bppp/p1np1n2/1p2p3/4P3/1BP2N1P/PP1P1PP1/RNBQR1K1",
 Ebano="r1bqkb1r/pppp1ppp/2n2n2/4p3/4P3/2N2N2/PPPP1PPP/R1BQKB1R",
 Boj="r1bqk2r/pppp1ppp/2n2n2/2b1p3/2B1P3/2P2N2/PP1P1PPP/RNBQK2R",
 Adria="rnbqk2r/ppp1bppp/4pn2/3p2B1/2PP4/2N2N2/PP2PPPP/R2QKB1R",
 Arce="r1bq1rk1/2p1bppp/p1np1n2/1p2p3/4P3/1BP2N2/PP1P1PPP/RNBQR1K1",
 Olmo="rnbqkb1r/1p2pppp/p2p1n2/8/3NP3/2N5/PPP2PPP/R1BQKB1R",
 Tejo="rnbqk1nr/pp3ppp/4p3/2ppP3/3P4/P1P5/2P2PPP/R1BQKBNR",
 Viena="r1bqkbnr/pppp1ppp/2n5/4p3/4PP2/2N5/PPPP2PP/R1BQKBNR",
 Balaustre="rnbqkb1r/ppp1pppp/5n2/3p4/3P1B2/5N2/PPP1PPPP/RN1QKB1R",
 Corcel="rnbqkb1r/pp2pppp/3p1n2/8/3NP3/2N5/PPP2PPP/R1BQKB1R")
ff = "".join(f'@font-face{{font-family:{s}{v};src:url({(R/f"fonts/ttf/Marfil{s}{v}-Regular.ttf").as_uri()})}}'
             for s in S for v in ("", "Color", "Tablero", "TableroColor"))
ff += "".join(f'@font-palette-values --p{i}{{font-family:VolutaTableroColor;base-palette:{i}}}' for i in (1, 2, 3))

def two(k): return f'<p>{E[k]}</p><p class="es" lang="es">{N[k]}</p>'
def row(f, mm, v="Color"): return f'<div class="p" style="font:{mm}mm/1.12 {f}{v}">' + "".join(f"<span>{c}</span>" for c in W+B) + "</div>"
def board(f, mm, v="TableroColor", fen=FENS["Escaque"], pal="normal"):
    return f'<div class="b" style="font:{mm/8}mm {f}{v};width:{mm}mm;height:{mm+.6}mm;font-palette:{pal}">{fen} w - - 0 1</div>'
def page(*x, c=""): return f'<section class="{c}">{"".join(x)}</section>'
def title(a, b): return f'<h2>{a} <span class="es" lang="es">{b}</span></h2>'

o = [page("<h1>Marfil</h1>", two("intro"), '<div class="end">', board("Voluta", 174, fen=FENS["Voluta"]), '<p class="lic">Luis Capitanache · Claude · SIL Open Font License 1.1</p></div>')]
for s in P + F:
    o.append(page(title(name(s), "") if s in P else title(s, "Token · Ficha"), two(s), row(s, 29), '<div class="two">', board(s, 84, fen=FENS.get(s, FENS["Escaque"])), board(s, 84, "Tablero", FENS.get(s, FENS["Escaque"])), "</div>",
                  f'<p class="n" style="font-family:{s},Inter,sans-serif">2.♘f3 ♞c6 3.♗b5 a6 4.♗xc6 ♛f6 5.O-O ♚d8 6.♖e1</p>' if s in P else "", c="s"))
for i in (0, 2, 4):
    o.append(page(title(E["initials"], N["initials"]) + two("initialsp") if not i else "",
      *(f'<article class="i"><div><h3>{name(s)}</h3>{two(s+"2" if s == "Capitel" else s)}</div><div class="two">'
        + "".join(f'<div>{board(s+l, 84)}</div>' for l in ("EN", "ES")) + "</div></article>" for s in I[i:i+2]),
      (title(E["palette"], N["palette"]) + '<div class="four">'
       + "".join(f'<div>{board("Voluta", 40.5, pal=p)}<p>{E[k]} <span class="es" lang="es">{N[k]}</span></p></div>'
                 for k, p in (("p0", "normal"), ("p1", "--p1"), ("p2", "--p2"), ("p3", "--p3"))) + "</div>"
       + f'<div class="end credit">{two("credit")}<p>github.com/lcapitanache/open-chess-fonts</p></div>') if i == 4 else "", c="h"))
html = f'''<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Marfil</title><style>{ff}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{color:#1d1b1a;font:11pt/1.45 Inter,system-ui,sans-serif;-webkit-print-color-adjust:exact}}
section{{width:210mm;height:297mm;padding:18mm;display:flex;flex-direction:column;break-after:page;overflow:hidden}}section:last-child{{break-after:auto}}
h1{{font-size:54pt;line-height:1;letter-spacing:-.03em;margin-bottom:7mm}}h2{{font-size:26pt;line-height:1.1;letter-spacing:-.02em;margin-bottom:4mm}}h3{{font-size:18pt;line-height:1.2;margin-bottom:1.5mm}}
section>p{{max-width:150mm}}.es{{color:#6b6661}}h2 .es{{font-weight:400}}
.p{{display:grid;grid-template-columns:repeat(6,1fr);text-align:center;margin:12mm 0}}.b{{white-space:nowrap;line-height:normal!important;overflow:clip;overflow-clip-margin:1mm}}
.two{{display:flex;justify-content:space-between}}.four{{display:flex;justify-content:space-between;margin-top:2mm}}.four p{{margin-top:2mm;font-size:10pt}}
.n{{font-size:15pt;margin-top:auto;max-width:none!important}}.end{{margin-top:auto}}.lic{{margin-top:6mm}}.credit{{font-size:9.5pt}}
.h{{gap:8.5mm}}.s .p{{margin:auto 0;line-height:1.25}}.s h2{{font-size:36pt}}.h>h2{{margin:0}}.h>h2+p{{margin-top:-6mm}}.h>p+p{{margin-top:-9mm}}
.i .two{{margin-top:5mm}}
</style>{"".join(o)}</html>'''
with tempfile.TemporaryDirectory() as d:
    h = pathlib.Path(d, "muestra.html"); h.write_text(html)
    subprocess.run([os.environ.get("CHROMIUM", "chromium"), "--headless", "--no-sandbox", "--allow-file-access-from-files", "--no-pdf-header-footer", "--disable-pdf-tagging",
                    f"--print-to-pdf={R/'muestra.pdf'}", h.as_uri()], check=True, stderr=subprocess.DEVNULL)
subprocess.run(["pdftoppm", "-f", "1", "-singlefile", "-scale-to-x", "1000", "-scale-to-y", "-1", "-png", R/"muestra.pdf", R/"portada"], check=True, stderr=subprocess.DEVNULL)

f = TTFont(R/"fonts/ttf/MarfilVolutaTablero-Regular.ttf"); G, C = f.getGlyphSet(), f.getBestCmap()
def tile(i):
    p = SVGPathPen(G, lambda v: str(round(v))); G[C[(0xE030 if i % 2 else 0xE020) + i]].draw(p)
    return f'<path transform="translate({4000*i} 3640) scale(1 -1)" d="{p.getCommands()}"/>'
(R/"piezas.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-110 -110 48220 4220"><path fill="#fff" stroke="#000" stroke-width="110" d="M-55-55H48055V4055H-55Z"/>'
                            + "".join(map(tile, range(12))) + "</svg>\n")
