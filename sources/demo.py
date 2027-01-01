#!/usr/bin/env python3
"""Genera ../demo.html, bilingüe y con las fuentes incrustadas. Ejecutar después de build.py."""
import base64, json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "")
S = ["Escaque", "Gambito", "Relieve", "Cantera", "Voluta", "Capitel", "CapitelEN", "CapitelES"]
name = lambda s: s.replace("EN", " EN").replace("ES", " ES")
T = {
 "en": {
  "intro": "Five free chess typefaces and a set of tokens. Type a FEN and the font draws the board: each diagram is a single line of text.",
  "fen": "Position (FEN)", "style": "Style", "palette": "Palette",
  "p0": "Wood", "p1": "Green", "p2": "Blue", "p3": "Gray",
  "Escaque": "General use and interfaces. Geometric, with a diamond motif.",
  "Gambito": "Books and printed diagrams. Classic, with engraved detail.",
  "Relieve": "On-screen boards. Turned pieces with volume.",
  "Cantera": "Titles, posters and logos. Straight lines and facets only.",
  "Voluta": "Title pages, books and boards. Fluted shafts and long curves.",
  "Capitel": "Tokens with the Voluta pieces, ringed by linked scrolls.",
  "CapitelEN": "The same tokens with English initials: K Q R B N P.",
  "CapitelES": "The same tokens with Spanish initials: R D T A C P.",
  "credit": "Created by Luis Capitanache with Claude. SIL Open Font License 1.1."},
 "es": {
  "intro": "Cinco tipografías de ajedrez y un juego de fichas, libres. Escribe un FEN y la fuente dibuja el tablero: cada diagrama es una línea de texto.",
  "fen": "Posición (FEN)", "style": "Estilo", "palette": "Paleta",
  "p0": "Madera", "p1": "Verde", "p2": "Azul", "p3": "Gris",
  "Escaque": "Uso general e interfaces. Geométrica, con el rombo como motivo.",
  "Gambito": "Libros y diagramas impresos. Clásica, con detalle de grabado.",
  "Relieve": "Tableros de pantalla. Piezas torneadas con volumen.",
  "Cantera": "Títulos, carteles y logotipos. Solo líneas rectas y facetas.",
  "Voluta": "Portadas, libros y tableros. Fustes con estrías y curvas largas.",
  "Capitel": "Fichas con las piezas de Voluta y un canto de volutas enlazadas.",
  "CapitelEN": "Las mismas fichas con las iniciales en inglés: K Q R B N P.",
  "CapitelES": "Las mismas fichas con las iniciales en español: R D T A C P.",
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
sec=''.join(f'''<section><div><h2>{name(s)}</h2><p data-t="{s}">{E[s]}</p><p class="n" style="font-family:{s},Georgia,serif">2.♘f3 ♞c6 3.♗b5 a6 4.♗xc6 ♛f6 5.O-O ♚d8 6.♖e1</p></div><div class="p" style="font-family:{s}Color">{''.join(f'<span>{c}</span>' for c in W+B)}</div></section>''' for s in S)
open(R+'demo.html','w').write('''<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Marfil</title><style>
'''+ff+'''*{box-sizing:border-box}body{margin:0;background:#fff;color:#1d1b1a;font:17px/1.5 system-ui,sans-serif}
main{max-width:1160px;margin:auto;padding:48px 24px 72px}
h1{font-size:52px;line-height:1;letter-spacing:-.03em;margin:0 0 12px}h2{font-size:26px;line-height:1.2;margin:0 0 6px}p{max-width:62ch;margin:0 0 12px}
section{display:grid;grid-template-columns:300px 1fr;gap:32px;align-items:center;padding:28px 0;border-top:1px solid #d9d4ce}
.p{font-size:min(13.5vw,112px);line-height:1;display:grid;grid-template-columns:repeat(6,1fr)}.p span{text-align:center}.n{font-size:20px;margin:0}
.c{display:flex;flex-wrap:wrap;gap:40px}.b{white-space:nowrap;line-height:normal;font-size:min(10.8vw,64px);width:8em}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}.l{display:flex;gap:4px}.l button{font:600 15px system-ui,sans-serif;min-width:44px;height:44px;border:1px solid transparent;border-radius:6px;background:none;color:inherit;cursor:pointer}.l button[aria-pressed=true]{border-color:#8a837c}label{display:block;font-weight:600;margin-bottom:6px}input,select{font:16px ui-monospace,monospace;padding:10px 12px;height:46px;border:1px solid #8a837c;border-radius:6px;background:#fff;color:inherit}input{width:100%}
form{display:grid;grid-template-columns:1fr auto auto;gap:16px;margin:32px 0 28px}
@media(max-width:800px){section{grid-template-columns:1fr;gap:16px}form{grid-template-columns:1fr 1fr}form div:first-child{grid-column:1/-1}select{width:100%}}
</style><main><header><h1>Marfil</h1><div class="l" role="group" aria-label="Language / Idioma"><button type="button" lang="en" aria-label="English">EN</button><button type="button" lang="es" aria-label="Español">ES</button></div></header><p data-t="intro">'''+E['intro']+'''</p>
<form onsubmit="return false"><div><label for="f" data-t="fen">Position (FEN)</label><input id="f" spellcheck="false" value="r1bqkbnr/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R b KQkq - 3 3"></div>
<div><label for="t" data-t="style">Style</label><select id="t">'''+''.join(f'<option value="{s}"{" selected" if s=="Relieve" else ""}>{name(s)}' for s in S)+'''</select></div>
<div><label for="s" data-t="palette">Palette</label><select id="s"><option value="normal" data-t="p0">Wood</option><option value="--p1" data-t="p1">Green</option><option value="--p2" data-t="p2">Blue</option><option value="--p3" data-t="p3">Gray</option></select></div></form>
<div class="c" style="margin-bottom:56px"><div class="b" id="x"></div><div class="b" id="y"></div></div>'''+sec+'''
<p data-t="credit" style="max-width:none;border-top:1px solid #d9d4ce;padding-top:28px;margin-top:0">'''+E['credit']+'''</p></main><script>const $=i=>document.getElementById(i),r=()=>{const x=$("x"),y=$("y"),t=$("t").value;x.textContent=y.textContent=$("f").value.trim();x.style.fontFamily=t+"TableroColor";y.style.fontFamily=t+"Tablero";x.style.fontPalette=$("s").value;/* nodos nuevos: fuerza el repintado en iOS */for(const e of [x,y])e.replaceWith(e.cloneNode(true))};$("f").oninput=$("s").onchange=$("t").onchange=r;r();
const T='''+json.dumps(T,ensure_ascii=False)+''',L=l=>{document.documentElement.lang=l;for(const e of document.querySelectorAll("[data-t]"))e.textContent=T[l][e.dataset.t];for(const b of document.querySelectorAll(".l button"))b.setAttribute("aria-pressed",b.lang==l)};
for(const b of document.querySelectorAll(".l button"))b.onclick=()=>{L(b.lang);try{localStorage.marfil=b.lang}catch{}};
let l;try{l=localStorage.marfil}catch{}L(T[l]?l:/^es/i.test(navigator.language)?"es":"en")</script></html>''')
