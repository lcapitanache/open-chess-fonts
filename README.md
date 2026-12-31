# Trebejos

Cinco tipografías de ajedrez originales y libres. Sirven para la notación (2.♘f3 ♞c6), para poner piezas sobre un tablero propio y para dibujar diagramas completos: escribes un FEN y la fuente dibuja la posición.

![Muestra de la colección](muestra.png)

Abre `demo.html` en el navegador para probarlas con tus posiciones.

## Estilos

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
| `Trebejos Gambito` | Piezas sueltas en Unicode (♔–♟), del color del texto. No contiene letras ni cifras: ponla delante de tu fuente. |
| `Trebejos Gambito Color` | Lo mismo con relleno, para cualquier fondo |
| `Trebejos Gambito Tablero` | Diagrama a partir de un FEN, con las casillas oscuras rayadas |
| `Trebejos Gambito Tablero Color` | Diagrama a partir de un FEN, en color y con cuatro paletas |

En `fonts/ttf` están los archivos para instalar y en `fonts/woff2` los de web.

## Uso en web

```css
@font-face {
  font-family: "Trebejos Blitz";
  src: url("fonts/woff2/TrebejosBlitz-Regular.woff2") format("woff2");
}
@font-face {
  font-family: "Trebejos Relieve Tablero Color";
  src: url("fonts/woff2/TrebejosRelieveTableroColor-Regular.woff2") format("woff2");
}
@font-palette-values --verde {
  font-family: "Trebejos Relieve Tablero Color";
  base-palette: 1;
}

.notacion { font-family: "Trebejos Blitz", sans-serif; }

.tablero {
  font-family: "Trebejos Relieve Tablero Color";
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

## Programas sin funciones OpenType

El tablero automático necesita las funciones `ccmp`, `calt` y `curs`. Si tu programa no las aplica, coloca cada casilla con estos códigos, presentes en todas las familias. Las casillas miden 1 em × 1 em.

| Código | Contenido |
|---|---|
| U+2654–265F | ♔♕♖♗♘♙♚♛♜♝♞♟ |
| U+E000–E005 | Silueta maciza de rey, dama, torre, alfil, caballo y peón |
| U+E010, U+E011 | Casilla vacía clara, oscura |
| U+E020–E02B | Las 12 piezas sobre casilla clara, en el orden Unicode |
| U+E030–E03B | Las 12 piezas sobre casilla oscura, en el orden Unicode |

En `Trebejos Blitz` y `Trebejos Blitz Color` las piezas Unicode tienen ancho proporcional. Para un tablero con Blitz, usa las familias `Tablero` o los códigos U+E020 en adelante.

## Compatibilidad

Comprobado: HarfBuzz (2001 posiciones por cada fuente de tablero) y Chromium. En iOS se ha visto funcionar el tablero en un color. Pendiente de probar: el color de Relieve en iOS, Firefox y procesadores de texto.

## Compilar

```bash
pip install fonttools brotli skia-pathops uharfbuzz
```

```bash
cd sources && python3 build.py && python3 test_fen.py
```

| Archivo | Función |
|---|---|
| `sources/estilos/*.py` | Dibujo de cada estilo |
| `sources/geometria.py` | Herramientas de dibujo comunes |
| `sources/build.py` | Genera las fuentes |
| `sources/test_fen.py` | Comprueba los tableros |

Para añadir un estilo, crea `sources/estilos/nombre.py` con un diccionario `SET` y añade el nombre a `STYLES` en `build.py`.

## Autoría

Creada por **Luis Capitanache** con [Claude](https://claude.com/claude-code), de Anthropic: Claude dibujó las piezas y escribió el código a partir de sus indicaciones.

## Licencia

Todo el proyecto, código incluido, se publica con la [SIL Open Font License 1.1](License.md). Puedes usarlo, estudiarlo, modificarlo, redistribuirlo e incluirlo en tus programas, también comerciales. Dos condiciones: las fuentes no se venden por sí solas, y las copias y versiones modificadas mantienen esta licencia y el aviso de autoría.
