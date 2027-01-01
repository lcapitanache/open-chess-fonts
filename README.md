# Marfil

**English** · [Español](#español)

## English

Thirteen original, free chess typefaces and eight token designs. Use them for notation, to place pieces on your own board, or to draw complete diagrams: type a FEN and the font draws the position. *Marfil* is Spanish for ivory.

<a href="muestra.pdf"><img src="portada.png" width="460" alt="Cover of the sample: a board set in Voluta"></a>

See the [sample of the collection (PDF)](muestra.pdf), or open `demo.html` in a browser to try them with your own positions.

### Styles

| Style | Made for | Character |
|---|---|---|
| **Escaque** | General use and interfaces | Geometric, with a tilted board square (a diamond) as its motif |
| **Cantera** | Titles, posters and logos | Straight lines only; faceted in color |
| **Voluta** | Title pages, books and boards | Straight fluted shafts and long curves, after the Ionic capital |
| **Ebano** | On-screen boards and diagrams | Clean turned pieces, with the detail kept for the knight and its block-cut mane |
| **Boj** | On-screen boards and diagrams | Collared pieces on domed bases, and a knight whose flowing mane ends in a curl. *Boj* is Spanish for boxwood |
| **Adria** | On-screen boards and diagrams | Dubrovnik-type pieces seen slightly from above. The balls of the king and the bishop take the opposite color. Named after the Adriatic Sea |
| **Arce** | On-screen boards and diagrams | Plain turned pieces with a hand-carved knight and a rook with a single slot. *Arce* is Spanish for maple |
| **Olmo** | On-screen boards and diagrams | Classic tournament pieces. The knight has a serrated mane and the bishop an open cut. *Olmo* is Spanish for elm |
| **Tejo** | On-screen boards and diagrams | French café pieces with sharp-edged collars. The knight is angular, with a stepped mane. *Tejo* is Spanish for yew |
| **Corcel** | On-screen boards and diagrams | Large heads with turned rims on short bodies, and a knight with a bristling mane. *Corcel* is Spanish for steed |
| **Brida** | On-screen boards and diagrams | Ringed bases, a queen with a scalloped rim, a king topped by a leaf between two balls, and a bridled knight. *Brida* is Spanish for bridle |
| **Sillar** | On-screen boards and diagrams | Drum bases, a rook built of stone blocks, a queen with a notched crown, a king with a plain flared cup instead of a cross, and a long-muzzled knight. *Sillar* is Spanish for ashlar |
| **Penacho** | On-screen boards and diagrams | Thin-edged discs on the collars and bases, a conical king, a queen with a scalloped crown, and a knight with its head tucked in and a feathered mane. *Penacho* is Spanish for plume |

From Ébano to Penacho, the bishops stand on two ribbons instead of a base, tied differently in each style.

**Tokens.** Flat pieces, like checkers, best on boards and at large sizes:

| Style | Figure | Character |
|---|---|---|
| **Capitel** | Voluta pieces | Ringed by linked scrolls |
| **Moneda** | Classic book pieces | Coin with a beaded rim |
| **Talla** | Cantera pieces | Octagonal cut stone, beveled in color |
| **Escudo** | Escaque pieces | Shield |
| **Capitel EN**, **Capitel ES** | Initials | Ornate letters, same rim as Capitel |
| **Casino EN**, **Casino ES** | Initials | Bold letters on a poker chip |
| **Sello EN**, **Sello ES** | Initials | Slab-serif letters on a wax seal |
| **Torno EN**, **Torno ES** | Initials | Heavy letters inside a bold ring |
| **Roseton EN**, **Roseton ES** | Initials | Light letters ringed by petals |

EN uses the English initials (K Q R B N P) and ES the Spanish ones (R D T A C P). All are typed the same way: the FEN always uses the English letters, and the font changes only the drawing.

Each style comes in four families:

| Family (example) | Contents |
|---|---|
| `Marfil Escaque` | Single pieces in Unicode (U+2654–265F), in the text color. It has no letters or digits: list it before your own font. |
| `Marfil Escaque Color` | The same pieces with a fill, for any background |
| `Marfil Escaque Tablero` | A diagram from a FEN, with hatched dark squares |
| `Marfil Escaque Tablero Color` | A diagram from a FEN, in color, with four palettes |

*Tablero* means board. `fonts/ttf` holds the files to install and `fonts/woff2` the ones for the web.

### Web use

```css
@font-face {
  font-family: "Marfil Escaque";
  src: url("fonts/woff2/MarfilEscaque-Regular.woff2") format("woff2");
}
@font-face {
  font-family: "Marfil Ebano Tablero Color";
  src: url("fonts/woff2/MarfilEbanoTableroColor-Regular.woff2") format("woff2");
}
@font-palette-values --green {
  font-family: "Marfil Ebano Tablero Color";
  base-palette: 1;
}

.notation { font-family: "Marfil Escaque", sans-serif; }

.board {
  font-family: "Marfil Ebano Tablero Color";
  font-size: 60px;        /* size of one square */
  line-height: normal;    /* the font already has the height of the board */
  letter-spacing: 0;
  white-space: nowrap;
  font-palette: --green;  /* optional */
}
```

```html
<p class="notation">2.♘f3 ♞c6</p>
<div class="board" role="img" aria-label="Starting position">rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1</div>
```

- **Palettes:** 0 wood, 1 green, 2 blue, 3 gray.
- **Your own colors:** use `override-colors`. Indexes: 0 fill, 1 ink, 2 light square, 3 dark square, 4 facet shadow (Cantera) or rim shadow (tokens), 5 body of the black pieces, 6 and 7 each shadow and highlight step of the gradient. Talla adds the tones of its bevel from index 8 on.
- **Color format:** all color fonts use COLRv0, the most widely supported. The soft gradient is made of translucent layers.
- **Single ranks:** type just the rank (`pppp1ppp`). It starts on a light square; with `font-feature-settings: "ss01"`, on a dark one.

### Programs without OpenType features

The automatic board needs the `ccmp`, `calt` and `curs` features. If your program does not apply them, place each square yourself with these codes, present in every family. Squares measure 1 em × 1 em.

| Code | Contents |
|---|---|
| U+2654–265F | <img src="piezas.svg" width="432" alt="King, queen, rook, bishop, knight and pawn: white, then black"> |
| U+E000–E005 | Solid silhouette of king, queen, rook, bishop, knight and pawn (in the tokens, the outline of the token) |
| U+E010, U+E011 | Empty light square, empty dark square |
| U+E020–E02B | The 12 pieces on a light square, in Unicode order |
| U+E030–E03B | The 12 pieces on a dark square, in Unicode order |

### Compatibility

Checked: HarfBuzz (2001 positions for each board font) and Chromium. The one-color board has been seen working on iOS. Not yet tested: color on iOS, Firefox and word processors.

### Building

```bash
pip install fonttools brotli skia-pathops uharfbuzz
```

```bash
cd sources && python3 build.py && python3 demo.py && python3 test_fen.py
```

| File | Purpose |
|---|---|
| `sources/estilos/*.py` | Drawing of each style; `fichas.py` holds the tokens except Capitel |
| `sources/geometria.py` | Shared drawing tools |
| `sources/build.py` | Builds the fonts |
| `sources/demo.py` | Builds `demo.html` (English and Spanish) |
| `sources/muestra.py` | Builds `muestra.pdf`, `portada.png` and `piezas.svg`; needs Chromium and `pdftoppm` |
| `sources/test_fen.py` | Checks the boards |
| `sources/calidad.py` | Measures the drawing and reports defects; [`CALIDAD.md`](sources/CALIDAD.md) is the checklist used before each release. Needs Pillow and numpy |

To add a style, create `sources/estilos/name.py` with a `SET` dictionary and add the name to `STYLES` in `build.py`.

### Credits

Created by **Luis Capitanache** with [Claude](https://claude.com/claude-code), by Anthropic.

### License

The whole project, code included, is released under the [SIL Open Font License 1.1](License.md). You may use, study, modify, redistribute and bundle it with your programs, commercial ones included. Two conditions: the fonts may not be sold on their own, and copies and modified versions keep this license and the copyright notice.

---

## Español

Trece tipografías de ajedrez y ocho diseños de fichas, originales y libres. Sirven para la notación, para poner piezas sobre un tablero propio y para dibujar diagramas completos: escribes un FEN y la fuente dibuja la posición.

<a href="muestra.pdf"><img src="portada.png" width="460" alt="Portada de la muestra: un tablero con Voluta"></a>

Mira la [muestra de la colección (PDF)](muestra.pdf) o abre `demo.html` en el navegador para probarlas con tus posiciones.

### Estilos

| Estilo | Pensado para | Carácter |
|---|---|---|
| **Escaque** | Uso general e interfaces | Geométrica, con el escaque girado (un rombo) como motivo |
| **Cantera** | Títulos, carteles y logotipos | Solo líneas rectas; en color, con facetas |
| **Voluta** | Portadas, libros y tableros | Fustes rectos con estrías y curvas largas, a partir del capitel jónico |
| **Ébano** | Tableros de pantalla y diagramas | Piezas torneadas y limpias; el detalle queda para el caballo y su crin en bloques |
| **Boj** | Tableros de pantalla y diagramas | Piezas con collarín y base abombada, y un caballo de crin suelta que termina en un rizo |
| **Adria** | Tableros de pantalla y diagramas | Piezas de tipo Dubrovnik vistas un poco desde arriba. Las bolitas del rey y del alfil son del color contrario. Toma su nombre del mar Adriático |
| **Arce** | Tableros de pantalla y diagramas | Piezas torneadas sobrias, con el caballo tallado a mano y la torre de una sola ranura |
| **Olmo** | Tableros de pantalla y diagramas | Piezas clásicas de torneo. El caballo lleva la crin dentada y el alfil, un corte abierto |
| **Tejo** | Tableros de pantalla y diagramas | Piezas de café francés, con collares de canto afilado. El caballo es anguloso, con la crin en escalera |
| **Corcel** | Tableros de pantalla y diagramas | Cabezas grandes de reborde torneado sobre cuerpos cortos, y un caballo de crin erizada |
| **Brida** | Tableros de pantalla y diagramas | Bases anilladas, una dama de borde ondulado, un rey rematado por una hoja entre dos bolas y un caballo embridado |
| **Sillar** | Tableros de pantalla y diagramas | Bases en tambor, una torre de bloques de piedra, una dama de corona dentada, un rey de copa lisa, sin cruz, y un caballo de hocico largo |
| **Penacho** | Tableros de pantalla y diagramas | Discos de canto afilado en cuellos y bases, un rey en cono, una dama de corona ondulada y un caballo de cabeza recogida con la crin en plumas |

De Ébano a Penacho, los alfiles se apoyan en dos listones en lugar de una base, con un arreglo distinto en cada estilo.

**Fichas.** Piezas planas, como las de damas. Lucen mejor en tableros y a buen tamaño:

| Estilo | Figura | Carácter |
|---|---|---|
| **Capitel** | Piezas de Voluta | Canto de volutas enlazadas |
| **Moneda** | Piezas clásicas de libro | Moneda con canto de perlas |
| **Talla** | Piezas de Cantera | Piedra tallada octogonal; en color, con bisel |
| **Escudo** | Piezas de Escaque | Escudo |
| **Capitel EN**, **Capitel ES** | Iniciales | Letra ornamental, con el mismo canto de Capitel |
| **Casino EN**, **Casino ES** | Iniciales | Letra gruesa en una ficha de juego |
| **Sello EN**, **Sello ES** | Iniciales | Letra con remates en un sello de lacre |
| **Torno EN**, **Torno ES** | Iniciales | Letra maciza dentro de un aro grueso |
| **Roseton EN**, **Roseton ES** | Iniciales | Letra ligera rodeada de pétalos |

EN lleva las iniciales en inglés (K Q R B N P) y ES en español (R D T A C P). Todas se escriben igual: el FEN usa siempre las letras inglesas y la fuente solo cambia el dibujo. «Roseton» y «Ebano» van sin tilde en el nombre de la fuente, por compatibilidad.

Cada estilo tiene cuatro familias:

| Familia (ejemplo) | Contenido |
|---|---|
| `Marfil Escaque` | Piezas sueltas en Unicode (U+2654–265F), del color del texto. No contiene letras ni cifras: ponla delante de tu fuente. |
| `Marfil Escaque Color` | Lo mismo con relleno, para cualquier fondo |
| `Marfil Escaque Tablero` | Diagrama a partir de un FEN, con las casillas oscuras rayadas |
| `Marfil Escaque Tablero Color` | Diagrama a partir de un FEN, en color y con cuatro paletas |

En `fonts/ttf` están los archivos para instalar y en `fonts/woff2` los de web.

### Uso en web

```css
@font-face {
  font-family: "Marfil Escaque";
  src: url("fonts/woff2/MarfilEscaque-Regular.woff2") format("woff2");
}
@font-face {
  font-family: "Marfil Ebano Tablero Color";
  src: url("fonts/woff2/MarfilEbanoTableroColor-Regular.woff2") format("woff2");
}
@font-palette-values --verde {
  font-family: "Marfil Ebano Tablero Color";
  base-palette: 1;
}

.notacion { font-family: "Marfil Escaque", sans-serif; }

.tablero {
  font-family: "Marfil Ebano Tablero Color";
  font-size: 60px;        /* tamaño de una casilla */
  line-height: normal;    /* la altura del tablero ya está en la fuente */
  letter-spacing: 0;
  white-space: nowrap;
  font-palette: --verde;  /* opcional */
}
```

```html
<p class="notacion">2.♘f3 ♞c6</p>
<div class="tablero" role="img" aria-label="Posición inicial">rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1</div>
```

- **Paletas:** 0 madera, 1 verde, 2 azul, 3 gris.
- **Colores propios:** con `override-colors`. Índices: 0 relleno, 1 tinta, 2 casilla clara, 3 casilla oscura, 4 sombra de faceta (Cantera) o del canto (fichas), 5 cuerpo de las negras, 6 y 7 cada paso de sombra y de brillo del degradado. Talla añade los tonos de su bisel a partir del índice 8.
- **Formato de color:** todas usan COLRv0, el más compatible. El degradado suave se consigue con capas translúcidas.
- **Filas sueltas:** escribe solo la fila (`pppp1ppp`). Empieza en casilla clara; con `font-feature-settings: "ss01"`, en oscura.

### Programas sin funciones OpenType

El tablero automático necesita las funciones `ccmp`, `calt` y `curs`. Si tu programa no las aplica, coloca cada casilla con estos códigos, presentes en todas las familias. Las casillas miden 1 em × 1 em.

| Código | Contenido |
|---|---|
| U+2654–265F | <img src="piezas.svg" width="432" alt="Rey, dama, torre, alfil, caballo y peón: blancas y después negras"> |
| U+E000–E005 | Silueta maciza de rey, dama, torre, alfil, caballo y peón (en las fichas, el contorno de la ficha) |
| U+E010, U+E011 | Casilla vacía clara, oscura |
| U+E020–E02B | Las 12 piezas sobre casilla clara, en el orden Unicode |
| U+E030–E03B | Las 12 piezas sobre casilla oscura, en el orden Unicode |

### Compatibilidad

Comprobado: HarfBuzz (2001 posiciones por cada fuente de tablero) y Chromium. En iOS se ha visto funcionar el tablero en un color. Pendiente de probar: el color en iOS, Firefox y procesadores de texto.

### Compilar

```bash
pip install fonttools brotli skia-pathops uharfbuzz
```

```bash
cd sources && python3 build.py && python3 demo.py && python3 test_fen.py
```

| Archivo | Función |
|---|---|
| `sources/estilos/*.py` | Dibujo de cada estilo; `fichas.py` reúne las fichas, salvo Capitel |
| `sources/geometria.py` | Herramientas de dibujo comunes |
| `sources/build.py` | Genera las fuentes |
| `sources/demo.py` | Genera `demo.html` (inglés y español) |
| `sources/muestra.py` | Genera `muestra.pdf`, `portada.png` y `piezas.svg`; requiere Chromium y `pdftoppm` |
| `sources/test_fen.py` | Comprueba los tableros |
| `sources/calidad.py` | Mide el dibujo y avisa de los defectos; [`CALIDAD.md`](sources/CALIDAD.md) es la lista que se revisa antes de cada versión. Requiere Pillow y numpy |

Para añadir un estilo, crea `sources/estilos/nombre.py` con un diccionario `SET` y añade el nombre a `STYLES` en `build.py`.

### Autoría

Creada por **Luis Capitanache** con [Claude](https://claude.com/claude-code), de Anthropic.

### Licencia

Todo el proyecto, código incluido, se publica con la [SIL Open Font License 1.1](License.md). Puedes usarlo, estudiarlo, modificarlo, redistribuirlo e incluirlo en tus programas, también comerciales. Dos condiciones: las fuentes no se venden por sí solas, y las copias y versiones modificadas mantienen esta licencia y el aviso de autoría.
