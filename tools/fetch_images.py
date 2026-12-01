#!/usr/bin/env python3
"""Télécharge toutes les images du site (hébergées chez Framer) dans assets/img/.
À lancer UNE FOIS depuis votre ordinateur, puis relancer tools/build.py :
    python3 tools/fetch_images.py && CONTACT_EMAIL=vous@exemple.fr python3 tools/build.py
Ensuite le site ne dépend plus de Framer."""
import re, pathlib, urllib.request, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)
FAV = "KWXA6ZsmfafAucrjZPNXPWCo.png"

ids = {FAV}
for f in ROOT.rglob("*.html"):
    ids |= set(re.findall(r"framerusercontent\.com/images/([\w.-]+\.(?:png|jpe?g|svg|webp|gif))", f.read_text(encoding="utf-8")))

for i in sorted(ids):
    dest = OUT / i
    if dest.exists():
        continue
    try:
        req = urllib.request.Request("https://framerusercontent.com/images/" + i, headers={"User-Agent": "Mozilla/5.0"})
        dest.write_bytes(urllib.request.urlopen(req, timeout=30).read())
        print("ok ", i)
    except Exception as ex:
        print("ERREUR", i, ex, file=sys.stderr)

fav = OUT / FAV
if fav.exists():
    for n in ("favicon.png", "apple-touch-icon.png"):
        (OUT / n).write_bytes(fav.read_bytes())
    print("favicon.png et apple-touch-icon.png créés (idéal : remplacer apple-touch-icon.png par une version 180×180)")
