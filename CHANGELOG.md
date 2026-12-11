# Journal des versions

## 1.0.0 — 2026-12-11 · « La pierre et l'étincelle »

- Première version du site vitrine de l'organisation `silex-forge`, publiée par GitHub Pages à l'adresse https://silex-forge.github.io/.
- Héros : un éclat de silex frappé par un cube de pyrite ; l'étincelle jaillit une fois au chargement et se rejoue en touchant la pierre (rien ne bouge sous `prefers-reduced-motion`) ; anneaux conchoïdaux centrés sur le point d'impact.
- « Où en est Silex » : ce qui marche et ce qui ne marche pas encore, d'après les README des projets au 2026-12-11.
- « Sept pierres, un système » : une fiche par projet (Silex, Basalte, Galet, Jaspe, Pyrite, Géode, Ardoise) avec rôle, raison du nom, état, version du dépôt, dernière release vérifiée par `gh release list`, liens ; mention de rustty, le futur terminal.
- « Ce qui tourne déjà » : rendus réels de Jaspe (exemple `vitrine`, planche de widgets qui suit le thème), sortie série du démarrage et sortie de l'outil Ardoise, recopiées des README et légendées « extrait » ; maquettes du bureau et d'une demande d'autorisation, capturées dans Chromium et légendées « maquette ».
- Schéma d'architecture en SVG en ligne (du micrologiciel au bureau, états marqués par une forme et pas seulement une couleur), produit par `outils/schema.py` ; liste des dépendances entre projets.
- Feuille de route des sept étapes avec l'état réel de chacune ; principes de fabrication avec chiffres cités tels quels des README et CHANGELOG.
- Identité dérivée de la charte de Jaspe : base minérale OKLCH 250, étincelle orange, coins taillés à 45°, strate opaque ; une teinte par pierre, dérivée par la règle de la charte et vérifiée à 4,5:1 au moins dans les deux thèmes ; polices Atkinson Hyperlegible Next et JetBrains Mono auto-hébergées (sous-ensembles WOFF2, OFL 1.1).
- Thèmes clair et sombre (`prefers-color-scheme`), mise en page du téléphone au grand écran, navigation au clavier, lien d'évitement, textes alternatifs, espaces insécables français (`outils/typographie.py`).
- Page anglaise (`/en/`), `404.html`, `robots.txt`, `sitemap.xml`, image de partage Open Graph, favicon SVG ; aucune ressource externe, aucun traceur, aucun cadriciel.
- `outils/verifier.py` : liens et ancres internes, dimensions et textes alternatifs des images, textes interdits (chemins de machine, adresses électroniques), version affichée, poids de l'accueil (252 Kio, polices et images comprises).
