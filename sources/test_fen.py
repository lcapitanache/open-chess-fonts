"""Comprueba con HarfBuzz que un FEN produce el tablero correcto: pieza, color y posición de cada casilla."""
import multiprocessing, random, uharfbuzz as hb
from build import STYLES
EM = 4000
START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
def rnd():
    rows = []
    for _ in range(8):
        r, e = "", 0
        for _ in range(8):
            if random.random() < random.choice((.2, .6, .95)): e += 1
            else: r += (str(e) if e else "") + random.choice("KQRBNPkqrbnp"); e = 0
        rows.append(r + (str(e) if e else ""))
    return "/".join(rows) + random.choice(("", " w - - 0 1", " b KQkq e3 12 34"))
def check(fam):
    random.seed(1)
    font = hb.Font(hb.Face(hb.Blob.from_file_path(f"../fonts/ttf/{fam}-Regular.ttf")))
    for fen in [START] + [rnd() for _ in range(2000)]:
        b = hb.Buffer(); b.add_str(fen); b.guess_segment_properties(); hb.shape(font, b)
        got, x = {}, 0
        for i, p in zip(b.glyph_infos, b.glyph_positions):
            g = font.glyph_to_string(i.codepoint)
            if g in ("light", "dark") or g[-2:] in (".l", ".d") and g[0] in "wb":
                got[(x+p.x_offset)//EM, -p.y_offset//EM] = g
            x += p.x_advance
        want = {}
        for y, row in enumerate(fen.split()[0].split("/")):
            c = 0
            for ch in row:
                for _ in range(int(ch) if ch.isdigit() else 1):
                    d = (c+y) % 2
                    want[c, y] = ("dark" if d else "light") if ch.isdigit() else \
                        ("w" if ch.isupper() else "b") + ch.upper() + (".d" if d else ".l")
                    c += 1
        assert got == want, fen
        assert x == 8*EM, (fen, x)
    print(fam, "2001 posiciones correctas")
if __name__ == "__main__":
    fams = [f"Marfil{s.replace(' ', '')}Tablero{c}" for s in STYLES for c in ("", "Color")]
    with multiprocessing.Pool() as pool: pool.map(check, fams, 1)
