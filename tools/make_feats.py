"""Pictures for the home page's "What they do" cards, put together from the real watch screens in assets/t2 and assets/r2.
Run again after the screens are re-rendered:  python3 tools/make_feats.py"""
from pathlib import Path
from PIL import Image

A = Path(__file__).resolve().parent.parent / "assets"
W, H = 720, 330


def load(p):
    return Image.open(A / p).convert("RGBA")


def sheet(items, name, gap, height, resample=Image.LANCZOS):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    ims = [i.resize((round(i.width * height / i.height), height), resample) for i in items]
    x = (W - sum(i.width for i in ims) - gap * (len(ims) - 1)) // 2
    for i in ims:
        out.alpha_composite(i, (x, (H - height) // 2))
        x += i.width + gap
    out.convert("RGB").save(A / "feat" / name, quality=90, method=6)


def hour(name):
    """The big hour on the Time 2 screen, trimmed to its white pixels."""
    im = load(f"t2/{name}.png").crop((190, 90, 425, 330))
    white = im.convert("RGB").split()
    mask = Image.eval(white[0], lambda v: 255 if v > 90 else 0)   # red channel: skips the green battery row
    return im.crop(mask.getbbox())


sheet([hour(n) for n in ("look_dots", "hero", "look_bold", "look_rounded")], "digits.webp", 34, 128)
sheet([load(f"t2/comp_{n}.png") for n in (0, 1, 2, 3, 4)], "slots.webp", 0, 210)
sheet([load("r2/hero.png"), load("r2/daylight_1.png")], "ring.webp", 40, 286)
rows = [load("t2/rows_korean.png").crop((100, 24, 500, 92)), load("t2/rows_text.png").crop((100, 24, 500, 92))]
two = Image.new("RGBA", (400, 150))
two.paste(rows[0], (0, 0)); two.paste(rows[1], (0, 82))
sheet([two], "text.webp", 0, 210)
sheet([load("t2/colours.png"), load("r2/colours.png")], "colours.webp", 50, 286)
sheet([load(f"t2/comp_{n}.png") for n in (5, 6, 7, 8, 9)], "requests.webp", 0, 210)
