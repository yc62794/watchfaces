#!/usr/bin/env python3
"""Make the site's heading font from the watch clock's bitmap font.

The watches draw their big clock from pixelfont_3d_21x11_bold.bdf (PixelFonts by mcer12, MIT):
every lit pixel of a glyph is one cell, 3 watch pixels apart, drawn as
  dots: a 2 x 2 square, scanline: a 3 x 2 bar, bold: a 3 x 3 block.
This turns the same bitmap into web fonts in those three looks, so the site's titles use the
very same letters as the clock.   python3 tools/make_webfont.py   ->  assets/fonts/YCDot-*.woff2
"""
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

ROOT = Path(__file__).resolve().parent.parent
BDF = ROOT / "tools" / "bdf" / "pixelfont_3d_21x11_bold.bdf"
U = 16                      # font units per watch pixel
P = 3 * U                   # one cell (font pixel) = 3 watch pixels
LOOKS = {"Dots": (2, 2), "Scanline": (3, 2), "Bold": (3, 3)}   # cell drawn as w x h watch pixels


def parse(path):
    font, cur, bitmap = {"glyphs": {}}, None, None
    for line in path.read_text(encoding="utf-8").splitlines():
        k, *v = line.split()
        if k == "FONT_ASCENT": font["ascent"] = int(v[0])
        elif k == "FONT_DESCENT": font["descent"] = int(v[0])
        elif k == "ENCODING": cur = {"code": int(v[0])}
        elif k == "DWIDTH": cur["adv"] = int(v[0])
        elif k == "BBX": cur["w"], cur["h"], cur["x"], cur["y"] = map(int, v)
        elif k == "BITMAP": bitmap = []
        elif k == "ENDCHAR":
            cur["rows"] = [int(r, 16) for r in bitmap]; font["glyphs"][cur["code"]] = cur; bitmap = None
        elif bitmap is not None: bitmap.append(k)
    return font


def build(font, look):
    cw, ch = LOOKS[look]
    names, cmap, glyphs, metrics = [".notdef"], {}, {}, {}
    empty = TTGlyphPen(None); glyphs[".notdef"] = empty.glyph(); metrics[".notdef"] = (font["glyphs"][32]["adv"] * P, 0)
    for code, g in sorted(font["glyphs"].items()):
        if not 32 <= code <= 126: continue
        name = "uni%04X" % code
        pen = TTGlyphPen(None)
        nbits = ((g["w"] + 7) // 8) * 8
        for r, bits in enumerate(g["rows"]):
            # row r counts down from the glyph's top; baseline at y = 0
            cell_y = (g["y"] + g["h"] - 1 - r)          # in cells, bottom of this row
            top = (cell_y + 1) * P                       # the watch draws a cell from its top edge
            c = 0
            while c < g["w"]:
                if not (bits >> (nbits - 1 - c)) & 1: c += 1; continue
                if look == "Dots":
                    runs = [(c, c)]; c += 1
                else:                                    # join touching cells in a row into one bar
                    s = c
                    while c + 1 < g["w"] and (bits >> (nbits - 2 - c)) & 1: c += 1
                    runs = [(s, c)]; c += 1
                for a, b in runs:
                    x0 = (g["x"] + a) * P; x1 = (g["x"] + b) * P + cw * U
                    y1 = top; y0 = top - ch * U
                    pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
        glyphs[name] = pen.glyph(); metrics[name] = (g["adv"] * P, 0)
        names.append(name); cmap[code] = name
    fb = FontBuilder(unitsPerEm=(font["ascent"] + font["descent"]) * P, isTTF=True)
    fb.setupGlyphOrder(names); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs); fb.setupHorizontalMetrics(metrics)
    asc, desc = font["ascent"] * P, font["descent"] * P
    fb.setupHorizontalHeader(ascent=asc, descent=-desc)
    fb.setupOS2(sTypoAscender=asc, sTypoDescender=-desc, sTypoLineGap=0, usWinAscent=asc, usWinDescent=desc)
    fb.setupNameTable({"familyName": "YC Dot " + look, "styleName": "Regular",
                       "copyright": "Glyphs: PixelFonts 3D 21x11 Bold by mcer12 (MIT). Dot looks: YC Watchfaces."})
    fb.setupPost(); fb.font.flavor = "woff2"
    out = ROOT / "assets" / "fonts" / f"YCDot-{look}.woff2"
    fb.save(out); return out


if __name__ == "__main__":
    f = parse(BDF)
    for look in LOOKS:
        print(build(f, look), "ok")
