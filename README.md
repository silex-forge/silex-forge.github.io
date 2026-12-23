# silex-forge.github.io

Le site vitrine de [Silex](https://github.com/silex-forge/silex), système d'exploitation écrit en Rust, et de ses projets à noms de pierres : Basalte, Galet, Quartz, Jaspe, Pyrite, Géode, Ardoise, Obsidienne, Onyx, Tourmaline et Grès. Il est publié par GitHub Pages à l'adresse **https://silex-forge.github.io/** (français) et **https://silex-forge.github.io/en/** (anglais).

Le site est fait de HTML et de CSS écrits à la main, sans JavaScript. Il n'utilise ni cadriciel, ni étape de construction, ni ressource externe, ni traceur.

Ses couleurs suivent la palette harmonisée de la charte de Jaspe (décidée le 2026-12-11) : thème sombre aux gris froids du basalte, thème clair sur le gris chaud du silex, accent bleu-vert du galet (`#65D0DC`, encre claire `#00717A`), et une teinte par pierre tirée de son logo. Chaque couple texte/fond tient 4,5:1 au moins, chaque bord de composant 3:1.

## Contenu

| Chemin | Ce que c'est |
|---|---|
| `index.html` | La page française, qui fait foi. |
| `en/index.html` | La page anglaise : même structure, mêmes images. |
| `404.html` | La page d'erreur, servie par GitHub Pages. |
| `style.css` | Toute la mise en forme : jetons de couleur des deux thèmes, teinte de chaque pierre, pans à 45°, strate, gisement des pierres de l'accroche (chacune sur son socle teinté, son nom et ce qu'elle est dessous ; elles se posent au chargement, immobiles sous `prefers-reduced-motion`), fiches, ancre active du menu sans script (`:target-current`, sinon `:target`), feuille d'impression. |
| `logos/` | Les logos des dix pierres, copiés à l'octet près de `design/logo/` du dépôt de Jaspe. Jamais redessinés, recolorés ni déclinés ; `logos/silex.svg` sert aussi d'icône de l'onglet. |
| `fonts/` | Atkinson Hyperlegible Next et JetBrains Mono, en sous-ensembles WOFF2, avec leur licence OFL. |
| `img/` | Captures du premier bureau et du menu de Galet sous QEMU (WebP sans perte), rendus réels et maquettes de Jaspe (WebP), image de partage (`partage.png`, faite des dix logos). |
| `outils/schema.py` | Dessine le schéma d'architecture et le réécrit dans les deux pages. |
| `outils/typographie.py` | Pose les espaces insécables français dans les pages françaises. |
| `outils/verifier.py` | Contrôle avant chaque commit : liens, ancres, images, logos (sommes SHA-256 de la charte), textes interdits, version, poids. |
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
python3 -I outils/typographie.py   # espaces insécables (idempotent)
python3 -I outils/verifier.py      # doit finir par « site vérifié »
```

Il faut aussi regarder la page à 390, 768 et 1440 px de large, en clair et en sombre.

## Mettre à jour une fiche

Une fiche décrit un projet tel que son `README.md` et son `CHANGELOG.md` le disent. Le site n'affirme rien de plus.

1. Lire le `README.md` et le `CHANGELOG.md` du projet, puis relever la dernière release publiée :
   `gh release list -R silex-forge/<projet> --limit 1`.
2. Dans `index.html`, trouver la fiche (`<li class="fiche t-<projet> …">`) et modifier le paragraphe `etat` (état et version), puis la ligne « Dernière release » et les liens. Vérifier chaque lien par `gh release view <tag> -R silex-forge/<projet>`.
3. Faire de même dans `en/index.html`.
4. Si l'état d'une étape change, mettre à jour la feuille de route (`<ol class="route">`) et, si besoin, l'état des boîtes dans `outils/schema.py` (`BOITES`, dernier champ : `plein`, `moitie` ou `vide`). Lancer ensuite `python3 -I outils/schema.py`.
5. Pour changer une citation chiffrée de « Comment c'est fabriqué », recopier la phrase telle quelle et nommer sa source.
6. Lancer les deux outils de vérification, puis augmenter la version dans `VERSION` et dans le pied des deux pages. Ajouter enfin une entrée en tête de `CHANGELOG.md`.

Pour remplacer une image, régénérer le rendu dans une copie du dépôt de Jaspe. Le convertir ensuite en WebP (sans perte pour les rendus, avec perte pour les captures de maquettes), puis reporter `width` et `height` dans les pages. `verifier.py` refuse des dimensions fausses.

## Changer un logo

Un logo ne se retouche jamais ici. Quand la charte de Jaspe en publie un nouveau, le recopier tel quel de `design/logo/` dans `logos/`, puis reporter sa somme SHA-256 dans `LOGOS` de `outils/verifier.py` : la vérification refuse tout fichier qui diffère de la charte.

## Ce que montrent les images

- **Captures du premier bureau** : `bureau-fichiers.webp` (740 × 555), `bureau-reglages-reseau.webp` (1024 × 768) et `bureau-terminal.webp` (840 × 630), captures de machine virtuelle (QEMU + OVMF, recadrées en 4:3, WebP sans perte) montrant Fichiers sur la partition d'essai `silex-essai` après redémarrage, Réglages sur le panneau Réseau et l'application Terminal en session d'écho.
- **Captures du menu de Galet** : `galet-menu-2560.webp` (760 × 530) et `galet-menu-mode-refuse.webp` (760 × 530), captures de machine virtuelle (QEMU + OVMF, recadrées, WebP sans perte) du menu habillé de Galet 0.8.1 (mode 2 560 × 1 600 ramené à l'échelle 1, et repli sur le mode du micrologiciel après un refus de `SetMode`).
- **Rendus réels** : `jaspe-vitrine-*.webp` (exemple `vitrine` de Jaspe) et `jaspe-widgets-*.webp` (planche de référence des widgets). Ils sont produits par le code de Jaspe 0.40.0 (palette des pierres) : la vitrine est rendue par `cargo run --release -p jaspe-widgets --example vitrine` depuis le tag, identique au pixel près à sa référence, la planche est la référence versée au même tag ; images WebP sans perte.
- **Maquettes** : `maquette-*.webp`, des pages HTML statiques de `design/mockups/` dans Jaspe, capturées dans Chromium sans tête. Elles sont légendées « Maquette » sur le site, parce que rien ne s'affiche encore sur Silex.
- Les sorties série (Basalte et Galet) et la sortie de l'outil Ardoise sont recopiées de leurs README et légendées « Extrait ».

## Licence

Le code du site est sous licence MIT (voir [`LICENSE`](LICENSE)). Les polices restent sous SIL OFL 1.1, les images et les logos de Jaspe sous MIT ou Apache-2.0, avec les icônes IconPark sous Apache-2.0. Les notices sont dans `LICENSE`.
