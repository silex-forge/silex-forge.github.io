#!/usr/bin/env python3
"""Contrôle du site, à lancer depuis la racine du dépôt avant chaque commit :

    python3 -I outils/verifier.py

Vérifie, pour chaque page HTML :
- que chaque lien et chaque ressource locale existe (fichier et ancre) ;
- que chaque image a un texte alternatif et des dimensions égales à celles du fichier ;
- qu'aucun chemin de machine ni adresse électronique n'apparaît ;
- que la version affichée est celle du fichier VERSION ;
et affiche le poids de la page d'accueil (HTML, CSS, JS, polices, images chargées d'emblée).
Bibliothèque standard seulement. Code de sortie 1 au premier défaut.
"""
import re
import struct
import sys
from html.parser import HTMLParser
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "en/index.html", "404.html"]
INTERDITS = [re.compile(r"/home/"), re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), re.compile(r"file://")]


class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.liens, self.ids, self.images = [], set(), []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for cle in ("href", "src", "srcset"):
            if cle in a and a[cle]:
                self.liens.append((tag, a[cle]))
        if tag == "img":
            self.images.append(a)


def dimensions(chemin):
    d = chemin.read_bytes()
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        if d[12:16] == b"VP8L":
            b = int.from_bytes(d[21:25], "little")
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        if d[12:16] == b"VP8 ":
            w, h = struct.unpack("<HH", d[26:30])
            return w & 0x3FFF, h & 0x3FFF
        if d[12:16] == b"VP8X":
            return int.from_bytes(d[24:27], "little") + 1, int.from_bytes(d[27:30], "little") + 1
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", d[16:24])
    return None


def local(page, url):
    url = url.split("#")[0].split("?")[0]
    if not url:
        return page
    p = RACINE / url.lstrip("/") if url.startswith("/") else page.parent / url
    return p / "index.html" if p.is_dir() else p


def main():
    defauts = []
    version = (RACINE / "VERSION").read_text().strip()
    lecteurs = {}
    for nom in PAGES:
        page = RACINE / nom
        lec = Lecteur()
        texte = page.read_text(encoding="utf-8")
        lec.feed(texte)
        lecteurs[page.resolve()] = lec
        for motif in INTERDITS:
            for m in motif.finditer(texte):
                defauts.append(f"{nom} : texte interdit « {m.group(0)} »")
        if nom != "404.html" and f">{version}<" not in texte:
            defauts.append(f"{nom} : la version {version} n'est pas affichée")
    for nom in PAGES:
        page = (RACINE / nom).resolve()
        lec = lecteurs[page]
        for tag, url in lec.liens:
            if re.match(r"^(https?:|mailto:)", url):
                continue
            cible = local(page, url).resolve()
            if not cible.exists():
                defauts.append(f"{nom} : {tag} vers {url} : fichier absent")
                continue
            if "#" in url and url.split("#")[1]:
                ancre = url.split("#")[1]
                ids = lecteurs[cible].ids if cible in lecteurs else set()
                if ancre not in ids:
                    defauts.append(f"{nom} : ancre #{ancre} absente de {cible.relative_to(RACINE)}")
        for img in lec.images:
            if not img.get("alt"):
                defauts.append(f"{nom} : image {img.get('src')} sans alt")
            dim = dimensions(local(page, img["src"]))
            if dim and (str(dim[0]), str(dim[1])) != (img.get("width"), img.get("height")):
                defauts.append(f"{nom} : {img['src']} mesure {dim[0]}×{dim[1]}, déclaré {img.get('width')}×{img.get('height')}")
    # poids de l'accueil : ce que le navigateur charge sans défiler (images paresseuses comprises, au pire)
    accueil = RACINE / "index.html"
    total = accueil.stat().st_size
    vus = set()
    for tag, url in lecteurs[accueil.resolve()].liens:
        if url.startswith("http") or tag == "a" or url in vus:
            continue
        vus.add(url)
        total += local(accueil, url).stat().st_size
    total += sum((RACINE / "fonts" / f).stat().st_size for f in ("atkinson-hyperlegible-next.woff2", "jetbrains-mono.woff2"))
    print(f"accueil : {total / 1024:.0f} Kio en tout (HTML, CSS, JS, polices, toutes les images)")
    if defauts:
        print("DÉFAUTS :", *defauts, sep="\n  ")
        sys.exit(1)
    print("site vérifié : liens, ancres, images, textes interdits, version")


if __name__ == "__main__":
    main()
