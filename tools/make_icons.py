#!/usr/bin/env python3
"""Génère les icônes du site (32, 192 et Apple 180) à partir du favicon Framer téléchargé par fetch_images.py.
Sans effet si le favicon n'a pas été téléchargé (les icônes déjà présentes sont conservées)."""
import pathlib
from PIL import Image
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "img"
src = OUT / "KWXA6ZsmfafAucrjZPNXPWCo.png"
if not src.exists():
    raise SystemExit("favicon Framer absent : icônes inchangées")
im = Image.open(src).convert("RGBA")
im.resize((32, 32), Image.LANCZOS).save(OUT / "favicon-32.png")
im.resize((192, 192), Image.LANCZOS).save(OUT / "icon-192.png")
# l'icône Apple doit être opaque : fond blanc sous les zones transparentes
bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
Image.alpha_composite(bg, im).convert("RGB").resize((180, 180), Image.LANCZOS).save(OUT / "apple-touch-icon.png")
print("icônes générées")
