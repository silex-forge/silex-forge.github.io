# silex-forge.github.io

Le site vitrine de [Silex](https://github.com/silex-forge/silex), système d'exploitation écrit en Rust, et de ses projets à noms de pierres : Basalte, Galet, Quartz, Jaspe, Opale, Ardoise, Tourmaline, Obsidienne, Onyx, Pyrite, Géode, Grès et Citrine. Il est publié par GitHub Pages à l'adresse **https://silex-forge.github.io/** (français) et **https://silex-forge.github.io/en/** (anglais).

Le site est fait de HTML, de CSS et d'un court script progressif (`decor.js`) écrits à la main. Il n'utilise ni cadriciel, ni étape de construction, ni ressource externe, ni traceur.

Ses couleurs suivent la palette harmonisée de la charte de Jaspe : thème sombre aux gris froids du basalte, thème clair sur le gris chaud du silex, accent bleu-vert du galet (`#65D0DC`, encre claire `#00717A`), et une teinte par pierre tirée de son logo. Chaque couple texte/fond tient 4,5:1 au moins, chaque bord de composant 3:1.

## Contenu

| Chemin | Ce que c'est |
|---|---|
| `index.html` | La page française, qui fait foi. |
| `en/index.html` | La page anglaise : même structure, mêmes images. |
| `404.html` | La page d'erreur, servie par GitHub Pages. |
| `style.css` | Toute la mise en forme fluide (360 px à 2 560 px) : jetons des deux thèmes, teintes des quatorze pierres, décor minéral (strates, poussière minérale, amas de cristaux SVG, veines par section, horizon rocheux et géode interactive), pans à 45°, barre collante (52 px sur mobile), gisement des pierres, fiches avec détails repliables, apparition douce au défilement (`prefers-reduced-motion` respecté), feuille d'impression. |
| `decor.js` | Script progressif léger : parallaxe des strates et cristaux au défilement, reflets au pointeur sur les pierres et ouverture interactive de la géode (désactivé sous `prefers-reduced-motion: reduce`). |
| `logos/` | Les logos des quatorze pierres, copiés à l'octet près de la charte et de la réserve. Jamais redessinés, recolorés ni déclinés ; `logos/silex.svg` sert aussi d'icône de l'onglet. |
| `fonts/` | Atkinson Hyperlegible Next et JetBrains Mono, en sous-ensembles WOFF2, avec leur licence OFL. |
| `img/` | Captures du premier bureau et du menu de Galet (WebP sans perte), rendus réels et maquettes de Jaspe (WebP), image de partage (`partage.png`, faite des treize logos). |
| `outils/schema.py` | Dessine le schéma d'architecture et le réécrit dans les deux pages. |
| `outils/typographie.py` | Pose les espaces insécables français dans les pages françaises. |
| `outils/verifier.py` | Contrôle avant chaque commit : liens, ancres, images, logos (sommes SHA-256), textes interdits, version, poids. |
| `robots.txt`, `sitemap.xml`, `.nojekyll` | Le reste de ce que sert Pages. |

## Prévisualiser

Les pages chargent leurs ressources par des chemins absolus (`/style.css`). Il faut donc les servir depuis la racine du dépôt :

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Ouvrir ensuite http://127.0.0.1:8000/ et http://127.0.0.1:8000/en/. Le thème suit celui de l'appareil. Pour voir l'autre thème, utiliser l'émulation `prefers-color-scheme` des outils de développement du navigateur.

## Vérifier avant de publier

Depuis la racine, avec Python 3.11 ou plus récent et sa bibliothèque standard seulement :

```sh
python3 -I outils/schema.py        # régénère le schéma d'architecture
python3 -I outils/typographie.py   # espaces insécables (idempotent)
python3 -I outils/verifier.py      # doit finir par « site vérifié »
```

Regarder la page à 390, 768, 1440 et 2560 px de large, en thème clair et en thème sombre.

## Mettre à jour une fiche

Une fiche décrit les fonctionnalités d'un projet d'après son `README.md` et son `CHANGELOG.md`.

1. Relever la dernière version publiée dans le dépôt du projet.
2. Mettre à jour `index.html` et `en/index.html` (version, fonctionnalités, liens de release).
3. Mettre à jour le schéma dans `outils/schema.py` si nécessaire, puis lancer `python3 -I outils/schema.py`.
4. Lancer `typographie.py` et `verifier.py`, augmenter `VERSION` et le pied des deux pages, puis ajouter une entrée en tête de `CHANGELOG.md`.

## Changer un logo

Un logo ne se retouche jamais ici. Le recopier tel quel dans `logos/`, puis reporter sa somme SHA-256 dans `LOGOS` de `outils/verifier.py`.

## Licence

Le code du site est sous licence MIT (voir [`LICENSE`](LICENSE)). Les polices restent sous SIL OFL 1.1, les images et les logos de Jaspe sous MIT ou Apache-2.0, avec les icônes IconPark sous Apache-2.0. Les notices sont dans `LICENSE`.
