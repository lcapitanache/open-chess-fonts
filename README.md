# Marfil

**English** · [Español](#español)

## English

Five original, free chess typefaces. Use them for notation (2.♘f3 ♞c6), to place pieces on your own board, or to draw complete diagrams: type a FEN and the font draws the position. *Marfil* is Spanish for ivory.

![Sample of the collection](muestra.png)

Open `demo.html` in a browser to try them with your own positions.

### Styles

| Style | Made for | Character |
|---|---|---|
| **Escaque** | General use and interfaces | Geometric, with a tilted board square (a diamond) as its motif |
| **Gambito** | Books and printed diagrams | Classic, with engraved detail |
| **Relieve** | On-screen boards | Turned pieces; shaded for volume in color |
| **Cantera** | Titles, posters and logos | Straight lines only; faceted in color |
| **Blitz** | Inline notation and very small sizes | Heavy strokes and proportional width |

Each style comes in four families:

| Family (example) | Contents |
|---|---|
| `Marfil Gambito` | Single pieces in Unicode (♔–♟), in the text color. It has no letters or digits: list it before your own font. |
| `Marfil Gambito Color` | The same pieces with a fill, for any background |
| `Marfil Gambito Tablero` | A diagram from a FEN, with hatched dark squares |
| `Marfil Gambito Tablero Color` | A diagram from a FEN, in color, with four palettes |

*Tablero* means board. `fonts/ttf` holds the files to install and `fonts/woff2` the ones for the web.

### Web use

```css
@font-face {
  font-family: "Marfil Blitz";
  src: url("fonts/woff2/MarfilBlitz-Regular.woff2") format("woff2");
}
@font-face {
  font-family: "Marfil Relieve Tablero Color";
  src: url("fonts/woff2/MarfilRelieveTableroColor-Regular.woff2") format("woff2");
}
@font-palette-values --green {
  font-family: "Marfil Relieve Tablero Color";
  base-palette: 1;
}

.notation { font-family: "Marfil Blitz", sans-serif; }

.board {
  font-family: "Marfil Relieve Tablero Color";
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
- **Your own colors:** use `override-colors`. Indexes: 0 fill, 1 ink, 2 light square, 3 dark square, 4 shadow and 5 highlight (Cantera), 6 and 7 each shadow and highlight step of the shading (Relieve).
- **Color format:** all color fonts use COLRv0, the most widely supported. Relieve gets its volume from translucent layers.
- **Single ranks:** type just the rank (`pppp1ppp`). It starts on a light square; with `font-feature-settings: "ss01"`, on a dark one.

### Programs without OpenType features

The automatic board needs the `ccmp`, `calt` and `curs` features. If your program does not apply them, place each square yourself with these codes, present in every family. Squares measure 1 em × 1 em.

| Code | Contents |
|---|---|
| U+2654–265F | ♔♕♖♗♘♙♚♛♜♝♞♟ |
| U+E000–E005 | Solid silhouette of king, queen, rook, bishop, knight and pawn |
| U+E010, U+E011 | Empty light square, empty dark square |
| U+E020–E02B | The 12 pieces on a light square, in Unicode order |
| U+E030–E03B | The 12 pieces on a dark square, in Unicode order |

In `Marfil Blitz` and `Marfil Blitz Color` the Unicode pieces have proportional width. For a Blitz board, use the `Tablero` families or the codes from U+E020 on.

### Compatibility

Checked: HarfBuzz (2001 positions for each board font) and Chromium. The one-color board has been seen working on iOS. Not yet tested: Relieve in color on iOS, Firefox and word processors.

### Building

```bash
pip install fonttools brotli skia-pathops uharfbuzz
```

```bash
cd sources && python3 build.py && python3 demo.py && python3 test_fen.py
```

| File | Purpose |
|---|---|
| `sources/estilos/*.py` | Drawing of each style |
| `sources/geometria.py` | Shared drawing tools |
| `sources/build.py` | Builds the fonts |
| `sources/demo.py` | Builds `demo.html` (English and Spanish) |
| `sources/test_fen.py` | Checks the boards |

To add a style, create `sources/estilos/name.py` with a `SET` dictionary and add the name to `STYLES` in `build.py`.

### Credits

Created by **Luis Capitanache** with [Claude](https://claude.com/claude-code), by Anthropic: Claude drew the pieces and wrote the code following Luis's directions.

### License

The whole project, code included, is released under the [SIL Open Font License 1.1](License.md). You may use, study, modify, redistribute and bundle it with your programs, commercial ones included. Two conditions: the fonts may not be sold on their own, and copies and modified versions keep this license and the copyright notice.

---

## Español

Cinco tipografías de ajedrez originales y libres. Sirven para la notación (2.♘f3 ♞c6), para poner piezas sobre un tablero propio y para dibujar diagramas completos: escribes un FEN y la fuente dibuja la posición.

Abre `demo.html` en el navegador para probarlas con tus posiciones.

### Estilos

| Estilo | Pensado para | Carácter |
|---|---|---|
| **Escaque** | Uso general e interfaces | Geométrica, con el escaque girado (un rombo) como motivo |
| **Gambito** | Libros y diagramas impresos | Clásica, con detalle de grabado |
| **Relieve** | Tableros de pantalla | Piezas torneadas; en color, con degradado de volumen |
| **Cantera** | Títulos, carteles y logotipos | Solo líneas rectas; en color, con facetas |
| **Blitz** | Notación en línea y tamaños mínimos | Trazo grueso y ancho proporcional |

Cada estilo tiene cuatro familias:

| Familia (ejemplo) | Contenido |
|---|---|
| `Marfil Gambito` | Piezas sueltas en Unicode (♔–♟), del color del texto. No contiene letras ni cifras: ponla delante de tu fuente. |
| `Marfil Gambito Color` | Lo mismo con relleno, para cualquier fondo |
| `Marfil Gambito Tablero` | Diagrama a partir de un FEN, con las casillas oscuras rayadas |
| `Marfil Gambito Tablero Color` | Diagrama a partir de un FEN, en color y con cuatro paletas |

En `fonts/ttf` están los archivos para instalar y en `fonts/woff2` los de web.

### Uso en web

```css
@font-face {
  font-family: "Marfil Blitz";
  src: url("fonts/woff2/MarfilBlitz-Regular.woff2") format("woff2");
}
@font-face {
  font-family: "Marfil Relieve Tablero Color";
  src: url("fonts/woff2/MarfilRelieveTableroColor-Regular.woff2") format("woff2");
}
@font-palette-values --verde {
  font-family: "Marfil Relieve Tablero Color";
  base-palette: 1;
}

.notacion { font-family: "Marfil Blitz", sans-serif; }

.tablero {
  font-family: "Marfil Relieve Tablero Color";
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
- **Colores propios:** con `override-colors`. Índices: 0 relleno, 1 tinta, 2 casilla clara, 3 casilla oscura, 4 sombra y 5 brillo (Cantera), 6 y 7 cada paso de sombra y de brillo del volumen (Relieve).
- **Formato de color:** todas usan COLRv0, el más compatible. El volumen de Relieve se consigue con capas translúcidas.
- **Filas sueltas:** escribe solo la fila (`pppp1ppp`). Empieza en casilla clara; con `font-feature-settings: "ss01"`, en oscura.

### Programas sin funciones OpenType

El tablero automático necesita las funciones `ccmp`, `calt` y `curs`. Si tu programa no las aplica, coloca cada casilla con estos códigos, presentes en todas las familias. Las casillas miden 1 em × 1 em.

| Código | Contenido |
|---|---|
| U+2654–265F | ♔♕♖♗♘♙♚♛♜♝♞♟ |
| U+E000–E005 | Silueta maciza de rey, dama, torre, alfil, caballo y peón |
| U+E010, U+E011 | Casilla vacía clara, oscura |
| U+E020–E02B | Las 12 piezas sobre casilla clara, en el orden Unicode |
| U+E030–E03B | Las 12 piezas sobre casilla oscura, en el orden Unicode |

En `Marfil Blitz` y `Marfil Blitz Color` las piezas Unicode tienen ancho proporcional. Para un tablero con Blitz, usa las familias `Tablero` o los códigos U+E020 en adelante.

### Compatibilidad

Comprobado: HarfBuzz (2001 posiciones por cada fuente de tablero) y Chromium. En iOS se ha visto funcionar el tablero en un color. Pendiente de probar: el color de Relieve en iOS, Firefox y procesadores de texto.

### Compilar

```bash
pip install fonttools brotli skia-pathops uharfbuzz
```

```bash
cd sources && python3 build.py && python3 demo.py && python3 test_fen.py
```

| Archivo | Función |
|---|---|
| `sources/estilos/*.py` | Dibujo de cada estilo |
| `sources/geometria.py` | Herramientas de dibujo comunes |
| `sources/build.py` | Genera las fuentes |
| `sources/demo.py` | Genera `demo.html` (inglés y español) |
| `sources/test_fen.py` | Comprueba los tableros |

Para añadir un estilo, crea `sources/estilos/nombre.py` con un diccionario `SET` y añade el nombre a `STYLES` en `build.py`.

### Autoría

Creada por **Luis Capitanache** con [Claude](https://claude.com/claude-code), de Anthropic: Claude dibujó las piezas y escribió el código a partir de sus indicaciones.

### Licencia

Todo el proyecto, código incluido, se publica con la [SIL Open Font License 1.1](License.md). Puedes usarlo, estudiarlo, modificarlo, redistribuirlo e incluirlo en tus programas, también comerciales. Dos condiciones: las fuentes no se venden por sí solas, y las copias y versiones modificadas mantienen esta licencia y el aviso de autoría.
