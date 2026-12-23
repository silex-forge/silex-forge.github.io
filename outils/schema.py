#!/usr/bin/env python3
"""Dessine le schéma d'architecture (SVG en ligne) et le réécrit dans les pages.

Le schéma vit entre les marqueurs <!-- schema:début --> et <!-- schema:fin -->
de index.html (français) et en/index.html (anglais). Modifier les libellés ou
les états ici, puis lancer depuis la racine du dépôt :

    python3 -I outils/schema.py

Bibliothèque standard seulement.
"""
from pathlib import Path
from html import escape

RACINE = Path(__file__).resolve().parent.parent
LARGEUR = 440

# états : "plein" = fonctionne sous QEMU, "moitie" = commencé, "vide" = conçu
TEXTES = {
    "fr": {
        "titre": "Architecture de Silex, du démarrage au bureau",
        "desc": "Le micrologiciel UEFI lance Galet, qui charge Basalte, le noyau. "
                "Basalte lance init et lui confie des capacités. En espace utilisateur, "
                "chaque élément est un processus isolé : pilotes (Quartz, dont PS/2, USB xHCI, NVMe, réseau et virtio-gpu sous QEMU), "
                "puis fichiers (Ardoise, partition d'essai, dossiers privés, quotas et chiffrement au repos sous QEMU) et terminal (journal du noyau en lecture seule, sans shell), "
                "puis le bureau (dessiné avec Jaspe, sur tampon du micrologiciel ou virtio-gpu sous QEMU) et les applications (installées par Géode), "
                "puis réseau (Tourmaline : virtio-net, TLS 1.3 d'essai et Wi-Fi sous QEMU), avec "
                "le coffre de mots de passe (Obsidienne) et la couche cryptographique commune (Onyx). "
                "Pyrite fournit la bibliothèque standard et le compilateur, qui construit un noyau reproductible démarré sur 4 cœurs sous QEMU.",
        "noyau": "Espace noyau",
        "user": "Espace utilisateur",
        "user2": "un processus isolé par boîte",
        "fl1": "lance le chargeur",
        "fl2": "charge le noyau, lui passe la main",
        "fl3": "lance init, lui confie des capacités",
        "boites": {
            "uefi": ("Micrologiciel UEFI de la machine", ""),
            "galet": ("Galet", "Amorceur : menu, chaînage, tables de pages"),
            "basalte": ("Basalte", "Kernel : mémoire, ordonnancement, messages, capacités"),
            "pilotes": ("Quartz", "Pilotes : PS/2, USB, NVMe, réseau, virtio-gpu"),
            "ardoise": ("Ardoise", "Fichiers : quotas, chiffré"),
            "terminal": ("Terminal", "journal noyau (Jaspe) ; shell à faire"),
            "bureau": ("Bureau", "Jaspe, écran ou virtio-gpu"),
            "apps": ("Applications", "installées par Géode"),
            "reseau": ("Tourmaline", "Réseau : DHCP, DNS, TCP, TLS, Wi-Fi (QEMU) ; SSH à faire"),
            "coffre": ("Obsidienne", "Coffre de mots de passe"),
            "onyx": ("Onyx", "Cryptographie, sans C"),
            "pyrite": ("Pyrite", "std, rustc, wild, sbuild : noyau repro (QEMU)"),
        },
    },
    "en": {
        "titre": "Silex architecture, from boot to desktop",
        "desc": "The UEFI firmware starts Galet, which loads Basalte, the kernel. "
                "Basalte starts init and hands it capabilities. In user space every "
                "element is an isolated process: drivers (Quartz, with PS/2, USB xHCI, NVMe, network and virtio-gpu under QEMU), "
                "then files (Ardoise, test partition, private folders, quotas and encryption at rest under QEMU) and the terminal (read-only kernel log, no shell yet), "
                "then the desktop (drawn with Jaspe, on the firmware screen or virtio-gpu under QEMU) and applications (installed by Géode), then "
                "networking (Tourmaline: virtio-net, test TLS 1.3 and Wi-Fi under QEMU), with the password vault (Obsidienne) and the shared cryptography "
                "layer (Onyx). Pyrite provides the standard library and the compiler, which builds a reproducible kernel booted on 4 cores under QEMU.",
        "noyau": "Kernel space",
        "user": "User space",
        "user2": "one isolated process per box",
        "fl1": "starts the loader",
        "fl2": "loads the kernel, hands over",
        "fl3": "starts init, hands it capabilities",
        "boites": {
            "uefi": ("The machine's UEFI firmware", ""),
            "galet": ("Galet", "Bootloader: menu, chainloading, page tables"),
            "basalte": ("Basalte", "Kernel: memory, scheduling, messages, capabilities"),
            "pilotes": ("Quartz", "Drivers: PS/2, USB, NVMe, network, virtio-gpu"),
            "ardoise": ("Ardoise", "Files: quotas, encrypted"),
            "terminal": ("Terminal", "kernel log (Jaspe); shell to build"),
            "bureau": ("Desktop", "Jaspe, screen or virtio-gpu"),
            "apps": ("Applications", "installed by Géode"),
            "reseau": ("Tourmaline", "Networking: DHCP, DNS, TCP, TLS, Wi-Fi (QEMU); SSH to build"),
            "coffre": ("Obsidienne", "Vault for passwords"),
            "onyx": ("Onyx", "Cryptography, no C"),
            "pyrite": ("Pyrite", "std, rustc, wild, sbuild: repro kernel (QEMU)"),
        },
    },
}

# (clé, x, y, largeur, hauteur, teinte, état)
BOITES = [
    ("uefi", 16, 8, 408, 40, None, None),
    ("galet", 16, 78, 408, 54, "galet", "plein"),
    ("basalte", 16, 196, 408, 54, "basalte", "moitie"),
    ("pilotes", 28, 322, 384, 54, "quartz", "moitie"),
    ("ardoise", 28, 396, 188, 54, "ardoise", "moitie"),
    ("terminal", 224, 396, 188, 54, "rustty", "moitie"),
    ("bureau", 28, 470, 188, 54, "jaspe", "moitie"),
    ("apps", 224, 470, 188, 54, "geode", "moitie"),
    ("reseau", 28, 544, 384, 54, "tourmaline", "moitie"),
    ("coffre", 28, 618, 188, 54, "obsidienne", "moitie"),
    ("onyx", 224, 618, 188, 54, "onyx", "moitie"),
    ("pyrite", 28, 692, 384, 54, "pyrite", "moitie"),
]
HAUTEUR = 774


def pans(x, y, w, h, p):
    pts = [(x + p, y), (x + w - p, y), (x + w, y + p), (x + w, y + h - p),
           (x + w - p, y + h), (x + p, y + h), (x, y + h - p), (x, y + p)]
    return " ".join(f"{a:g},{b:g}" for a, b in pts)


def signe(etat, x, y):
    s = 14
    losange = f"{x + s / 2:g},{y:g} {x + s:g},{y + s / 2:g} {x + s / 2:g},{y + s:g} {x:g},{y + s / 2:g}"
    if etat == "plein":
        return f'<polygon class="signe-plein" points="{losange}"/>'
    if etat == "moitie":
        demi = f"{x + s / 2:g},{y:g} {x + s / 2:g},{y + s:g} {x:g},{y + s / 2:g}"
        return (f'<g class="signe-moitie"><polygon class="m" points="{demi}"/>'
                f'<polygon points="{losange}"/></g>')
    return f'<polygon class="signe-vide" points="{losange}"/>'


def fleche(x, y1, y2, libelle=None, ly=None):
    out = [f'<line class="fleche" x1="{x}" y1="{y1}" x2="{x}" y2="{y2 - 7}"/>',
           f'<polygon class="pointe" points="{x - 5},{y2 - 8} {x + 5},{y2 - 8} {x},{y2}"/>']
    if libelle:
        out.append(f'<text class="petit" x="{x + 12}" y="{ly:g}">{escape(libelle)}</text>')
    return "\n".join(out)


def dessiner(langue):
    t = TEXTES[langue]
    ident = f"schema-{langue}"
    o = ['<div class="schema-defile" tabindex="0" role="group" aria-label="' + escape(t["titre"]) + '">',
         f'<svg class="schema" viewBox="0 0 {LARGEUR} {HAUTEUR}" role="img" '
         f'aria-labelledby="{ident}-t {ident}-d" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{ident}-t">{escape(t["titre"])}</title>',
         f'<desc id="{ident}-d">{escape(t["desc"])}</desc>']
    # zones
    o.append(f'<polygon class="zone-fond" points="{pans(4, 170, 432, 92, 6)}"/>')
    o.append(f'<polygon class="zone" points="{pans(4, 170, 432, 92, 6)}"/>')
    o.append(f'<text class="zone-titre" x="16" y="189">{escape(t["noyau"])}</text>')
    o.append(f'<polygon class="zone-fond" points="{pans(4, 290, 432, 474, 6)}"/>')
    o.append(f'<polygon class="zone" points="{pans(4, 290, 432, 474, 6)}"/>')
    o.append(f'<text class="zone-titre" x="16" y="310">{escape(t["user"])}</text>')
    o.append(f'<text class="petit" x="232" y="310">{escape(t["user2"])}</text>')
    # flèches entre les étages
    o.append(fleche(220, 48, 78, t["fl1"], 67))
    o.append(fleche(220, 132, 196, t["fl2"], 156))
    o.append(fleche(220, 250, 322, t["fl3"], 280))
    o.append(fleche(122, 376, 396))
    o.append(fleche(318, 376, 396))
    o.append(fleche(122, 450, 470))
    o.append(fleche(318, 450, 470))
    for cle, x, y, w, h, teinte, etat in BOITES:
        titre, detail = t["boites"][cle]
        classe = f' class="t-{teinte}"' if teinte else ""
        o.append(f"<g{classe}>")
        o.append(f'<polygon class="strate-s" points="{pans(x, y + 3, w, h, 4)}"/>')
        o.append(f'<polygon class="boite" points="{pans(x, y, w, h, 4)}"/>')
        if teinte:
            o.append(f'<rect class="t-fill" x="{x}" y="{y + 4}" width="5" height="{h - 8}"/>')
        if detail:
            o.append(f'<text class="titre" x="{x + 16}" y="{y + 23}">{escape(titre)}</text>')
            o.append(f'<text class="petit" x="{x + 16}" y="{y + 42}">{escape(detail)}</text>')
        else:
            o.append(f'<text class="titre" x="{x + w / 2:g}" y="{y + 26}" text-anchor="middle">{escape(titre)}</text>')
        if etat:
            o.append(signe(etat, x + w - 24, y + 10))
        o.append("</g>")
    o.append("</svg>")
    o.append("</div>")
    return "\n".join(o)


def main():
    for langue, chemin in (("fr", RACINE / "index.html"), ("en", RACINE / "en" / "index.html")):
        if not chemin.exists():
            continue
        texte = chemin.read_text(encoding="utf-8")
        debut, fin = "<!-- schema:début -->", "<!-- schema:fin -->"
        i, j = texte.index(debut) + len(debut), texte.index(fin)
        chemin.write_text(texte[:i] + "\n" + dessiner(langue) + "\n" + texte[j:], encoding="utf-8")
        print(f"schéma écrit dans {chemin.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
