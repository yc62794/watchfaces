"""Site icon: daylight ring, 10:10 hands and a dot at 6 o'clock.
Writes assets/favicon.png (rounded) and assets/apple-touch-icon.png (square; phones round it).
Needs: pip install cairocffi pillow
"""
import io, math, os
import cairocffi as c
from PIL import Image

N = 512
WHITE = (255, 255, 255)
NIGHT, DAY, SUNRISE, SUNSET = (0, 85, 170), (255, 170, 0), (255, 170, 255), (255, 85, 0)
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")


def draw(rounded):
    s = c.ImageSurface(c.FORMAT_ARGB32, N, N)
    g = c.Context(s)
    col = lambda t: g.set_source_rgb(*[v / 255 for v in t])
    if rounded:
        r = 112
        for x, y, a in ((N - r, r, -90), (N - r, N - r, 0), (r, N - r, 90), (r, r, 180)):
            g.arc(x, y, r, math.radians(a), math.radians(a + 90))
        g.close_path()
    else:
        g.rectangle(0, 0, N, N)
    col((0, 0, 0)); g.fill()
    g.set_line_width(48)
    for a, b, t in ((200, 340, DAY), (340, 362, SUNSET), (2, 178, NIGHT), (178, 200, SUNRISE)):
        col(t); g.arc(256, 256, 186, math.radians(a), math.radians(b)); g.stroke()
    g.set_line_cap(c.LINE_CAP_ROUND); col(WHITE)
    for ang, length, w in ((-55, 88, 46), (48, 126, 38)):
        a = math.radians(ang - 90)
        g.set_line_width(w); g.move_to(256, 262)
        g.line_to(256 + length * math.cos(a), 262 + length * math.sin(a)); g.stroke()
    col(SUNSET); g.arc(256, 352, 25, 0, 7); g.fill()
    b = io.BytesIO(); s.write_to_png(b); b.seek(0)
    return Image.open(b).convert("RGBA")


draw(True).resize((96, 96), Image.LANCZOS).save(os.path.join(OUT, "favicon.png"))
draw(False).convert("RGB").resize((180, 180), Image.LANCZOS).save(os.path.join(OUT, "apple-touch-icon.png"))
