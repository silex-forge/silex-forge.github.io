# Journal des versions

## 1.1.0 — 2026-12-11 · « Une huitième pierre »

- Nouvelle fiche : **Obsidienne**, le coffre de mots de passe du système (`vaultd`), au même format que les autres (rôle, sens du nom, état, dernière release) ; dite telle qu'elle est : conception, format v1 et deux crates sur l'hôte (version 0.1.4), aucun service utilisable. Teinte `t-obsidienne` (lie-de-vin, 4,5:1 au moins dans les deux thèmes), pierre dessinée, boîte « coffre » ajoutée au schéma d'architecture (`outils/schema.py`).
- « Sept pierres » devient « Huit pierres » (titre, description de partage, pages française et anglaise).
- Versions et états relus à la tête de chaque dépôt : Silex 0.10.3, Basalte 0.6.4 (jalon 1.6 clos, relecture finale indépendante en cours de correction, toujours aucune release), Galet 0.2.0 (menu dessiné par Jaspe, première release avec binaire), Jaspe 0.35.0, Géode 0.5.0 (jalons G.1 à G.3, signatures et chaîne de confiance ; dernière release v0.4.0), Ardoise 0.3.0 (format v2), Pyrite inchangée.
- Dans « Ce qui tourne déjà » : les **vraies captures** du menu de Galet sous QEMU, en sombre et en clair (`img/galet-menu-*.webp`, copiées de `docs/captures/` de Galet), légendées comme captures réelles ; bannière de l'extrait série passée à 0.6.4.
- Décisions de conception reflétées, marquées « prévu » ou « décidé, pas construit » : tout ce qui n'est pas dans le noyau tourne confiné en espace utilisateur, pilotes compris ; comptes d'utilisateurs et connexion ; chiffrement par utilisateur ; mise à jour du système et magasin dans Géode ; cryptographie en Rust seulement. Dépendances : ligne d'Obsidienne ; feuille de route : étapes 1, 2, 3, 6 et 7 complétées.
- Chiffres des principes de fabrication relus à la source : 49 scénarios QEMU (Basalte), 123 tests (Ardoise), Géode importe deux crates de cryptographie (`sha2`, `ed25519-dalek`).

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
