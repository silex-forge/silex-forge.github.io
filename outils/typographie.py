#!/usr/bin/env python3
"""Pose les espaces insécables de la typographie française dans les pages
françaises (index.html, 404.html) : avant « : ; ? ! » et à l'intérieur des
guillemets. Ne touche ni aux balises, ni aux attributs, ni aux blocs <pre>,
<code>, <script>, <style>, <svg>. Idempotent. Depuis la racine du dépôt :

    python3 -I outils/typographie.py
"""
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
NBSP = " "
PROTEGES = re.compile(r"(<(pre|code|script|style|svg)\b.*?</\2>|<[^>]+>)", re.S)


def corriger(texte):
    texte = re.sub(r" ([:;?!»])", NBSP + r"\1", texte)
    texte = re.sub(r"« ", "«" + NBSP, texte)
    return texte


def traiter(page):
    morceaux, dernier = [], 0
    for m in PROTEGES.finditer(page):
        morceaux.append(corriger(page[dernier:m.start()]))
        morceaux.append(m.group(0))
        dernier = m.end()
    morceaux.append(corriger(page[dernier:]))
    return "".join(morceaux)


def main():
    for nom in ("index.html", "404.html"):
        chemin = RACINE / nom
        if chemin.exists():
            avant = chemin.read_text(encoding="utf-8")
            apres = traiter(avant)
            chemin.write_text(apres, encoding="utf-8")
            print(f"{nom} : {sum(1 for a, b in zip(avant, apres) if a != b) if len(avant) == len(apres) else 'modifié'}")


if __name__ == "__main__":
    main()
