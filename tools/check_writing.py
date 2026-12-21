#!/usr/bin/env python3
"""Relit les textes du site et signale les tournures qui sonnent « écrit par une IA ».
Usage : python3 tools/check_writing.py   (code de sortie 1 s'il reste des alertes)"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
FILES = [ROOT/"build.py", ROOT/"data_a.py", ROOT/"data_b.py", ROOT/"data_c.py", ROOT/"data_d.py"]
RULES = [
 (r" — ", "tiret cadratin : préférer deux-points, virgule ou point"),
 (r"\bsimples?\b|\bsimplement\b", "« simple » : mot passe-partout, dire ce qui est vraiment facile"),
 (r"\bvrai(e|s|es)?\b", "« vrai » : mot passe-partout"),
 (r"quelque soit", "faute : quel que soit"),
 (r"\bl[’']un des (plus|meilleurs)", "superlatif vague"),
 (r"\b(innovant|incontournable|sur mesure|cl[ée]s? en main|au c(œ|oe)ur de|véritable|unique en son genre|révolutionn\w+|boost\w*|sublim\w+)\b", "mot de brochure"),
 (r"\bn[’']est pas (seulement|juste)\b|\bpas seulement\b", "construction « pas seulement X, mais Y »"),
 (r"\bde A à Z\b|\bà la fois\b.*\bet\b.*\bet\b", "énumération creuse"),
 (r"!", "point d'exclamation"),
]
bad = 0
for f in FILES:
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith(("#", "import", "from")): continue
        for rx, why in RULES:
            for m in re.finditer(rx, line, re.I):
                if rx == r"!" and ("!=" in line or "<!" in line or "!important" in line): continue
                bad += 1
                print(f"{f.name}:{n}: {why} -> …{line[max(0,m.start()-30):m.end()+30].strip()}…")
print("OK, rien à signaler" if not bad else f"{bad} alerte(s)")
sys.exit(1 if bad else 0)
