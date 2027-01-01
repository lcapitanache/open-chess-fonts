# Control de calidad del dibujo

Toda versión pasa por aquí **antes de publicarse**: primero `calidad.py`, después un revisor adversarial.
Cada punto de la lista es un defecto que ya apareció alguna vez. No debe repetirse.

## 1. Medición

```bash
cd sources && python3 build.py && python3 test_fen.py && python3 calidad.py
```

`calidad.py` mide las fuentes generadas. Tiene que terminar en «sin defectos medibles». Un estilo nuevo se añade a su lista `ESTILOS`.
No se relaja un umbral para que pase una pieza: se corrige el dibujo. Los puntos marcados con ⚙ los mide el programa.

## 2. Lista

**Líneas y uniones**
1. ⚙ Una sola línea en cada unión. Nunca dos contornos pegados (empalme) ni una rendija entre ellos.
2. El contorno y las uniones de las blancas miden lo mismo, 29 unidades, en todas las piezas y en todos los juegos. Solo van más finos los detalles: crines, pliegues, adornos.
3. ⚙ No falta ninguna línea: el cuello se separa del collar y de la base, y cada disco, del siguiente. Arce y Olmo son la excepción aprobada: el cuello se funde con el collar.
4. ⚙ Sin restos de línea fina, hilos, puntos sueltos ni huecos diminutos. La franja blanca de cada collar acaba lisa a los lados, sin bultos ni puntas que suban junto a la cabeza.
5. ⚙ Las líneas blancas de las negras no tocan el borde de la pieza ni se acercan a menos de 6 unidades.
6. ⚙ Pocas líneas horizontales: nunca varias tan juntas que se confundan a 40 px. Entre dos líneas de las negras quedan al menos 22 unidades.

**Forma**

7. ⚙ La cabeza del peón es un círculo, en las blancas y en las negras, y en las negras la línea que tiene debajo sigue su curva. En las blancas, el borde inferior de esa línea va casi recto, para que la franja del collar quede lisa. La perspectiva no la deforma.
8. Los remates (bola, gota, cruz) se apoyan en la pieza: ni flotan ni quedan unidos por un punto. Debajo de la bola o la gota, la línea de la cabeza sigue entera: no se corta en dos piquitos.
9. ⚙ Las piezas torneadas son simétricas; la base es igual a izquierda y derecha, con las mismas curvas.
10. Pies y peanas de contorno continuo, sin picos ni escalones accidentales.
11. Cabezas grandes, cuello delgado y base corta. Las proporciones son parejas dentro del juego y entre juegos.

**Alfiles de los siete juegos torneados**

- Llevan dos listones al pie en lugar de base, y cada juego tiene los suyos: no se igualan entre sí. Los dos salen del nudo limpios, sin rendijas, y no rozan la falda.
- En las negras los listones van macizos, y la línea que los separa de la falda queda algo más alta que en las blancas.

**Blancas y negras**

12. ⚙ Ninguna mancha negra en las blancas, ni relleno o hueco que no esté en el dibujo. Los remates del rey y del alfil de Adria son negros a propósito.
13. ⚙ La negra es la misma pieza que la blanca: mismas partes y mismas líneas, en el mismo sitio y con la misma forma. Se admite que lleve además la línea del borde de la corona del rey, que no dibuje la unión del remate (cruz o bola) y que su cruz y su cabeza de peón sean algo menores, porque lo macizo se ve más grande.
14. El caballo conserva sus rasgos en los dos colores: una sola oreja si se ve de perfil, ojo, boca y crin legibles. La fosa nasal no toca el contorno; en la blanca puede ir algo más adentro, porque su línea es más gruesa.

**Conjunto**

15. A 40 px se distingue cada pieza de las demás, sobre casilla clara y oscura.
16. Las cuatro familias (normal, Color, Tablero, Tablero Color) muestran el mismo dibujo, y el relleno de color no asoma por fuera del contorno.
17. Las imágenes de muestra salen de las fuentes que se van a publicar, no de una versión anterior.

## 3. Revisor adversarial

Lo hace un agente que no ha dibujado las piezas. Recibe esta lista y las imágenes, no las conclusiones del autor. Encargo:

> Tu trabajo es encontrar defectos, no dar el visto bueno. Genera imágenes desde `fonts/ttf`, de las 12 piezas de cada estilo, a 1000 px y a 40 px.
> Amplía cada unión, cada remate y cada base. Recorre los 17 puntos, pieza por pieza, y compara cada blanca con su negra.
> Por cada defecto di estilo, pieza, color, sitio, punto de la lista y gravedad (bloquea / menor). Si dudas, inclúyelo y dilo.

Lo que bloquea se corrige, y se repiten la medición y la revisión. Lo menor se corrige o se comunica a quien aprueba la versión.
Si aparece un defecto de un tipo nuevo, se añade a la lista y, si se puede medir, a `calidad.py`.
