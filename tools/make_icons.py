#!/usr/bin/env python3
"""Dessine les icônes du site : un « m » sombre sur une tuile crème (32, 192 et Apple 180).
Sans effet si la police Poppins est absente : les icônes déjà présentes sont conservées."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "img"
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
CREAM, INK = (248, 236, 222), (24, 24, 24)
if not pathlib.Path(FONT).exists():
    print("police absente : icônes inchangées"); raise SystemExit(0)

def tile(size, rounded):
    S = 1024
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0) if rounded else CREAM + (255,))
    d = ImageDraw.Draw(im)
    if rounded:
        d.rounded_rectangle((0, 0, S - 1, S - 1), radius=int(S * .22), fill=CREAM + (255,))
    f = ImageFont.truetype(FONT, int(S * .78))
    l, t, r, b = d.textbbox((0, 0), "m", font=f)
    d.text(((S - (r - l)) / 2 - l, (S - (b - t)) / 2 - t), "m", font=f, fill=INK)
    return im.resize((size, size), Image.LANCZOS)

tile(32, True).save(OUT / "favicon-32.png")
tile(192, True).save(OUT / "icon-192.png")
tile(180, False).convert("RGB").save(OUT / "apple-touch-icon.png")
print("icônes générées")
