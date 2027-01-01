#!/usr/bin/env python3
"""Genera ../demo.html, bilingüe y con las fuentes incrustadas. Ejecutar después de build.py."""
import base64, json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "")
P = ["Escaque", "Gambito", "Relieve", "Cantera", "Voluta", "Ebano", "Boj", "Adria", "Arce", "Olmo", "Tejo", "Viena", "Balaustre", "Corcel"]               # piezas
F = ["Capitel", "Moneda", "Talla", "Escudo"]                               # fichas con pieza
I = ["Capitel", "Casino", "Sello", "Torno", "Roseton"]                     # fichas con inicial, EN y ES
S = P + F + [n + l for n in I for l in ("EN", "ES")]
def name(s):
    s = s.replace("Roseton", "Rosetón").replace("Ebano", "Ébano"); return s[:-2] + " " + s[-2:] if s[-2:] in ("EN", "ES") else s
T = {
 "en": {
  "intro": "Fourteen free chess typefaces and eight token designs. Type a FEN and the font draws the board: each diagram is a single line of text.",
  "fen": "Position (FEN)", "style": "Style", "palette": "Palette",
  "p0": "Wood", "p1": "Green", "p2": "Blue", "p3": "Gray",
  "Escaque": "General use and interfaces. Geometric, with a diamond motif.",
  "Gambito": "Books and printed diagrams. Classic, with engraved detail.",
  "Relieve": "On-screen boards. Turned pieces with volume.",
  "Cantera": "Titles, posters and logos. Straight lines and facets only.",
  "Voluta": "Title pages, books and boards. Fluted shafts and long curves.",
  "Ebano": "On-screen boards and diagrams. Clean turned pieces; the detail is in the knight.",
  "Boj": "On-screen boards and diagrams. Collared pieces on domed bases, and a knight with a flowing mane.",
  "Adria": "On-screen boards and diagrams. Dubrovnik-type pieces seen slightly from above; the bishop's ball takes the opposite color.",
  "Arce": "On-screen boards and diagrams. Plain turned pieces with a hand-carved knight and a rook with a single slot.",
  "Olmo": "On-screen boards and diagrams. Classic tournament pieces; the knight has a serrated mane and the bishop an open cut.",
  "Tejo": "On-screen boards and diagrams. French café pieces; the knight is angular, with a stepped mane.",
  "Viena": "On-screen boards and diagrams. Viennese coffeehouse pieces on bell-shaped bases; the bishop's cap takes the opposite color.",
  "Balaustre": "On-screen boards and diagrams. Pear-shaped turned bodies, a ringed tower, an open-mitred bishop and a full-maned knight.",
  "Corcel": "On-screen boards and diagrams. Large heads with turned rims, and a knight with a bristling mane.",
  "pieces": "Pieces", "tokens": "Tokens", "initials": "Tokens with initials",
  "tokensp": "Flat pieces, like checkers, with the figures of each style.",
  "initialsp": "Each design comes in two versions: English initials (EN) and Spanish initials (ES).",
  "Capitel": "The Voluta pieces, ringed by linked scrolls.",
  "Moneda": "The Gambito pieces on a coin with a beaded rim.",
  "Talla": "The Cantera pieces on an octagonal cut stone.",
  "Escudo": "The Escaque pieces on a shield.",
  "Capitel2": "Ornate letters with scroll ends.", "Casino": "Bold letters on a poker chip.",
  "Sello": "Slab-serif letters on a wax seal.", "Torno": "Heavy letters inside a bold ring.",
  "Roseton": "Light letters ringed by petals.",
  "credit": "Created by Luis Capitanache with Claude. SIL Open Font License 1.1."},
 "es": {
  "intro": "Catorce tipografías de ajedrez y ocho diseños de fichas, libres. Escribe un FEN y la fuente dibuja el tablero: cada diagrama es una línea de texto.",
  "fen": "Posición (FEN)", "style": "Estilo", "palette": "Paleta",
  "p0": "Madera", "p1": "Verde", "p2": "Azul", "p3": "Gris",
  "Escaque": "Uso general e interfaces. Geométrica, con el rombo como motivo.",
  "Gambito": "Libros y diagramas impresos. Clásica, con detalle de grabado.",
  "Relieve": "Tableros de pantalla. Piezas torneadas con volumen.",
  "Cantera": "Títulos, carteles y logotipos. Solo líneas rectas y facetas.",
  "Voluta": "Portadas, libros y tableros. Fustes con estrías y curvas largas.",
  "Ebano": "Tableros de pantalla y diagramas. Piezas torneadas y limpias; el detalle está en el caballo.",
  "Boj": "Tableros de pantalla y diagramas. Piezas con collarín y base abombada, y un caballo de crin suelta.",
  "Adria": "Tableros de pantalla y diagramas. Piezas de tipo Dubrovnik vistas un poco desde arriba; la bolita del alfil es del color contrario.",
  "Arce": "Tableros de pantalla y diagramas. Piezas torneadas sobrias, con el caballo tallado a mano y la torre de una sola ranura.",
  "Olmo": "Tableros de pantalla y diagramas. Piezas clásicas de torneo; el caballo lleva la crin dentada y el alfil, un corte abierto.",
  "Tejo": "Tableros de pantalla y diagramas. Piezas de café francés; el caballo es anguloso, con la crin en escalera.",
  "Viena": "Tableros de pantalla y diagramas. Piezas de café vienés con base en campana; el gorro del alfil es del color contrario.",
  "Balaustre": "Tableros de pantalla y diagramas. Cuerpos torneados en pera, torre de anillos, alfil de mitra abierta y caballo de gran crin.",
  "Corcel": "Tableros de pantalla y diagramas. Cabezas grandes de reborde torneado y un caballo de crin erizada.",
  "pieces": "Piezas", "tokens": "Fichas", "initials": "Fichas con iniciales",
  "tokensp": "Piezas planas, como las de damas, con las figuras de cada estilo.",
  "initialsp": "Cada diseño tiene dos versiones: con iniciales en inglés (EN) y en español (ES).",
  "Capitel": "Las piezas de Voluta, con un canto de volutas enlazadas.",
  "Moneda": "Las piezas de Gambito en una moneda con canto de perlas.",
  "Talla": "Las piezas de Cantera en una piedra tallada octogonal.",
  "Escudo": "Las piezas de Escaque en un escudo.",
  "Capitel2": "Letra ornamental con remates en voluta.", "Casino": "Letra gruesa en una ficha de juego.",
  "Sello": "Letra con remates en un sello de lacre.", "Torno": "Letra maciza dentro de un aro grueso.",
  "Roseton": "Letra ligera rodeada de pétalos.",
  "credit": "Creada por Luis Capitanache con Claude. Licencia SIL Open Font License 1.1."}}
E = T["en"]
ff=''
for s in S:
  for v in ("","Color","Tablero","TableroColor"):
    d=base64.b64encode(open(R+f'fonts/woff2/Marfil{s}{v}-Regular.woff2','rb').read()).decode()
    ff+=f'@font-face{{font-family:{s}{v};src:url(data:font/woff2;base64,{d}) format("woff2")}}\n'
fam=','.join(s+'TableroColor' for s in S)
ff+=''.join(f'@font-palette-values --p{i}{{font-family:{fam};base-palette:{i}}}\n' for i in (1,2,3))
W="♔♕♖♗♘♙";B="♚♛♜♝♞♟"
def grid(f, k=""): return f'<div class="p{k}" style="font-family:{f}Color">' + "".join(f"<span>{c}</span>" for c in W+B) + "</div>"
def head(k): return f'<h2 class="g" data-t="{k}">{E[k]}</h2><p data-t="{k}p">{E[k+"p"]}</p>'
sec = "".join(f'''<section><div><h3>{name(s)}</h3><p data-t="{s}">{E[s]}</p><p class="n" style="font-family:{s},Georgia,serif">2.♘f3 ♞c6 3.♗b5 a6 4.♗xc6 ♛f6 5.O-O ♚d8 6.♖e1</p></div>{grid(s)}</section>''' for s in P)
sec += head("tokens") + "".join(f'''<section><div><h3>{s}</h3><p data-t="{s}">{E[s]}</p></div>{grid(s)}</section>''' for s in F)
sec += head("initials") + "".join(f'''<section><div><h3>{name(s)}</h3><p data-t="{k}">{E[k]}</p></div><div class="two">{grid(s+"EN", " s")}{grid(s+"ES", " s")}</div></section>'''
                                  for s in I for k in [s+"2" if s == "Capitel" else s])
def opts(l): return "".join(f'<option value="{s}"{" selected" if s=="Relieve" else ""}>{name(s)}' for s in l)
open(R+'demo.html','w').write('''<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Marfil</title><style>
'''+ff+'''*{box-sizing:border-box}body{margin:0;background:#fff;color:#1d1b1a;font:17px/1.5 system-ui,sans-serif}
main{max-width:1160px;margin:auto;padding:48px 24px 72px}
h1{font-size:52px;line-height:1;letter-spacing:-.03em;margin:0 0 12px}h2{font-size:34px;line-height:1.15;letter-spacing:-.02em;margin:0 0 6px}h3{font-size:26px;line-height:1.2;margin:0 0 6px}.g{margin-top:56px;padding-top:0}.g+p{margin-bottom:24px}p{max-width:62ch;margin:0 0 12px}
section{display:grid;grid-template-columns:300px 1fr;gap:32px;align-items:center;padding:28px 0;border-top:1px solid #d9d4ce}
.p{font-size:min(13.5vw,112px);line-height:1;display:grid;grid-template-columns:repeat(6,1fr)}.p span{text-align:center}.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}.s{font-size:min(13.5vw,62px)}.n{font-size:20px;margin:0}
.c{display:flex;flex-wrap:wrap;gap:40px}.b{white-space:nowrap;line-height:normal;font-size:min(10.8vw,64px);width:8em}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}.l{display:flex;gap:4px}.l button{font:600 15px system-ui,sans-serif;min-width:44px;height:44px;border:1px solid transparent;border-radius:6px;background:none;color:inherit;cursor:pointer}.l button[aria-pressed=true]{border-color:#8a837c}label{display:block;font-weight:600;margin-bottom:6px}input,select{font:16px ui-monospace,monospace;padding:10px 12px;height:46px;border:1px solid #8a837c;border-radius:6px;background:#fff;color:inherit}input{width:100%}
form{display:grid;grid-template-columns:1fr auto auto;gap:16px;margin:32px 0 28px}
@media(max-width:800px){section,.two{grid-template-columns:1fr;gap:16px}.s{font-size:13.5vw}form{grid-template-columns:1fr 1fr}form div:first-child{grid-column:1/-1}select{width:100%}}
</style><main><header><h1>Marfil</h1><div class="l" role="group" aria-label="Language / Idioma"><button type="button" lang="en" aria-label="English">EN</button><button type="button" lang="es" aria-label="Español">ES</button></div></header><p data-t="intro">'''+E['intro']+'''</p>
<form onsubmit="return false"><div><label for="f" data-t="fen">Position (FEN)</label><input id="f" spellcheck="false" value="r1bqkbnr/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R b KQkq - 3 3"></div>
<div><label for="t" data-t="style">Style</label><select id="t"><optgroup data-l="pieces" label="Pieces">'''+opts(P)+'''<optgroup data-l="tokens" label="Tokens">'''+opts(S[len(P):])+'''</select></div>
<div><label for="s" data-t="palette">Palette</label><select id="s"><option value="normal" data-t="p0">Wood</option><option value="--p1" data-t="p1">Green</option><option value="--p2" data-t="p2">Blue</option><option value="--p3" data-t="p3">Gray</option></select></div></form>
<div class="c" style="margin-bottom:56px"><div class="b" id="x"></div><div class="b" id="y"></div></div>'''+sec+'''
<p data-t="credit" style="max-width:none;border-top:1px solid #d9d4ce;padding-top:28px;margin-top:0">'''+E['credit']+'''</p></main><script>const $=i=>document.getElementById(i),r=()=>{const x=$("x"),y=$("y"),t=$("t").value;x.textContent=y.textContent=$("f").value.trim();x.style.fontFamily=t+"TableroColor";y.style.fontFamily=t+"Tablero";x.style.fontPalette=$("s").value;/* nodos nuevos: fuerza el repintado en iOS */for(const e of [x,y])e.replaceWith(e.cloneNode(true))};$("f").oninput=$("s").onchange=$("t").onchange=r;r();
const T='''+json.dumps(T,ensure_ascii=False)+''',L=l=>{document.documentElement.lang=l;for(const e of document.querySelectorAll("[data-t]"))e.textContent=T[l][e.dataset.t];for(const e of document.querySelectorAll("[data-l]"))e.label=T[l][e.dataset.l];for(const b of document.querySelectorAll(".l button"))b.setAttribute("aria-pressed",b.lang==l)};
for(const b of document.querySelectorAll(".l button"))b.onclick=()=>{L(b.lang);try{localStorage.marfil=b.lang}catch{}};
let l;try{l=localStorage.marfil}catch{}L(T[l]?l:/^es/i.test(navigator.language)?"es":"en")</script></html>''')
