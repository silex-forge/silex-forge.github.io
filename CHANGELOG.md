# Journal des versions

## 1.6.0 — 2026-12-15 · « Fichiers, Matériel, souris USB et Notes qui enregistre »

- **Sections « Où en est Silex » et « Le premier bureau »** (FR et EN) remises à l'heure des versions publiées le 2026-12-15 (Silex 0.24.0, Galet 0.6.0, Basalte 0.7.17, Quartz 0.16.1, Jaspe 0.59.0, Ardoise 0.10.2) : distinction claire entre ce qui a tourné sur matériel réel (un portable du commerce, clé 0.22.0 : bureau, Matériel, Fichiers, souris USB, arrêt ; écran resté en 800 × 600 sans cause établie) et ce qui n'a tourné que sous machine virtuelle (0.23.0, 0.24.0, Notes qui enregistre, diagnostic d'écran et choix manuel du mode). Mentions obsolètes « USB pas encore géré » corrigées partout ; limites dites franchement (fichiers en mémoire, pas encore de pilote de disque, `ext4d` non embarqué, pas de réseau, pas de terminal, pas de pavé tactile, pas de concentrateurs USB).
- **Captures du bureau renouvelées** (`img/bureau-fichiers.webp` 740 × 555, `img/bureau-materiel.webp` 744 × 558, `img/bureau-notes-enregistre.webp` 1024 × 768 ; WebP sans perte recadrés en 4:3, 29,8 Kio au total) : captures de machine virtuelle (QEMU + OVMF) de Silex 0.24.0 montrant Fichiers sur volume en mémoire, Matériel et Notes enregistrant `essai.txt`, légendées comme captures de machine virtuelle. Les trois anciennes captures (`bureau-lanceur.webp`, `bureau-notes.webp`, `bureau-a-propos.webp`) sont retirées.
- **Fiches des pierres, schéma d'architecture et feuille de route** mis à jour (FR et EN) : Silex 0.24.0, Basalte 0.7.17 (arrêt et redémarrage, journal des services, noyau livré), Galet 0.6.0 (résolution, diagnostic d'écran, choix manuel du mode), Quartz 0.16.1 (clavier et souris USB par xHCI, gestionnaire de périphériques), Jaspe 0.59.0 (Fichiers, Matériel, Notes), Ardoise 0.10.2 (service de fichiers en mémoire, ext4 en lecture seule).
- **Poids de l'accueil** : 341 Kio contre 334 (+7 Kio). Version 1.6.0 dans `VERSION` et le pied des deux pages ; `README.md` mis à jour.

## 1.5.1 — 2026-12-13 · « Des captures du bureau lisibles »

- **Captures de la section « Le premier bureau » remplacées** (en français et en anglais) : les trois vues en 1280 × 800, où le bureau n'occupait que le coin haut gauche avec un texte minuscule, sont remplacées par des recadrages sans agrandissement au ratio 4:3 tirés de captures 800 × 600 en WebP sans perte (`img/bureau-lanceur.webp` en 696 × 522, `img/bureau-notes.webp` en 640 × 480, `img/bureau-a-propos.webp` en 600 × 450 ; 22,6 Kio au total contre 28,5). Le panneau latéral, le champ de recherche, « Notes », « bonjour » et « À propos » sont désormais lisibles en trois colonnes à 1440 px comme empilés à 390 px.
- **Attributs et textes alternatifs** mis à jour dans `index.html` et `en/index.html` pour refléter exactement les nouvelles dimensions et le cadrage.
- **Poids de l'accueil** : 334 Kio contre 339 (−5 Kio). Version 1.5.1 dans `VERSION` et le pied des deux pages.

## 1.5.0 — 2026-12-13 · « Le premier bureau »

- **Nouvelle section « Le premier bureau »** (en français et en anglais, `#bureau`, entrée dans la barre de navigation) : trois captures de machine virtuelle (QEMU + OVMF, 1280 × 800, WebP sans perte : `img/bureau-lanceur.webp`, `img/bureau-notes.webp`, `img/bureau-a-propos.webp`, 28,5 Kio au total) et récit sobre du premier bureau sous QEMU (Galet, Basalte, `init`, pilote PS/2 isolé de Quartz relancé s'il meurt, bureau de Jaspe) et du premier démarrage jusqu'au bureau sur un portable du commerce (16 cœurs, 32 Gio, 800 × 600, clavier reconnu, sans pointeur), avec les deux défauts matériels trouvés et corrigés.
- **« Où en est Silex » et feuille de route** mis à jour en français et en anglais : premier bureau assemblé, premier démarrage sur matériel réel, et limites explicites (pas de fichiers persistants, pas de pilote de disque, pas d'USB, pas de réseau, pas de terminal, pas d'applications en processus isolés, résolution native non assemblée, pas d'extinction propre, noyau de débogage sur les clés d'essai, aucun binaire prêt à installer).
- **Fiches des dix pierres** alignées sur la dernière version taguée et, lorsqu'elle diffère, la version de travail dite « en cours, non publiée » : Silex 0.1.0 (0.14.3 en cours), Basalte 0.7.3 (0.7.13 en cours), Galet corrigée sur v0.4.1 (0.5.0 en cours), Quartz 0.7.0 (0.13.0 en cours), Jaspe 0.43.0 (0.55.1 en cours), Pyrite 0.1.0 (0.1.1 en cours), Géode 0.5.1 (0.5.6 en cours), Ardoise 0.4.1 (0.6.0 en cours), Obsidienne 0.2.12, Onyx 0.13.0.
- **Schéma d'architecture** (`outils/schema.py`) : Quartz mentionne le pilote PS/2 isolé en service, le bureau (Jaspe) tient l'écran directement.
- **Image de partage** (`img/partage.png`, 1200 × 630) régénérée avec les dix pierres (Quartz ajouté dans la rangée des neuf pierres sœurs) et texte alternatif `og:image:alt` mis à jour.
- **Poids de l'accueil** : 339 Kio contre 306 (+33 Kio : trois captures WebP sans perte, nouvelle section et CSS). Version 1.5.0 dans `VERSION` et le pied des deux pages.

## 1.4.0 — 2026-12-13 · « Dix pierres, avec Quartz »

- **Dixième pierre : Quartz (Pilotes / Drivers)** : logo `logos/quartz.svg` copié à l'octet près de `design/logo/quartz.svg` de la charte de Jaspe (somme SHA-256 vérifiée par `outils/verifier.py`), teinte `.t-quartz` tirée de la charte (`#337344` / `#D2E8D5` en clair, `#8ED09C` / `#2B3D2E` en sombre, contrastes ≥ 4,5:1). Fiche ajoutée, grille d'accueil réorganisée pour dix pierres (Silex centré au-dessus des neuf pierres sœurs), schéma d'architecture (`outils/schema.py`), dépendances, feuille de route, pied de page et compteurs mis à jour en français et en anglais.
- **États des projets relus** (version taguée, et tête committée si elle est en avance) : Silex 0.1.0 (tête 0.11.3), Basalte 0.7.3 (jalons 1.7 et 1.9 clos, 1.8 commencé, journal à l'écran, 73 scénarios QEMU, défauts de sécurité 0.6.2–0.6.12 corrigés), Galet 0.3.0 (tête 0.4.1), Quartz 0.6.0 (tête 0.7.0), Jaspe 0.42.0 (lanceur d'applications ; tête 0.46.0), Pyrite 0.1.0 (tête 0.1.1), Géode 0.5.1 (tête 0.5.6), Ardoise 0.4.1 (jalon A.2 clos, écriture en copie sur écriture), Obsidienne 0.2.12 (verrouillage et inactivité sur Onyx 0.13.0), Onyx 0.13.0 (toujours sans audit publié).
- **Où en est Silex** mis à jour en français et en anglais d'après les journaux des versions taguées (ce qui n'est que commité est dit en cours) : supervision et relance par `init`, journal du noyau à l'écran, écriture d'Ardoise, coffre d'Obsidienne, logique pure de Quartz ; matériel réel tenu sobrement (le chargeur affiche son menu et lance un autre système ; le noyau n'a pas encore été vu démarrer sur matériel réel).
- **Poids de l'accueil** : 306 Kio contre 301 (+5 Kio : logo SVG de Quartz, CSS et fiches). Version 1.4.0 dans `VERSION` et le pied des deux pages.

## 1.3.2 — 2026-12-12 · « Un premier pas hors de QEMU »

- **Où en est Silex** : premier démarrage sur une vraie machine le 12 décembre 2026, depuis une clé USB ; le menu de Galet 0.3.0 s'affiche et lance un autre système installé. Le noyau Basalte n'affiche encore rien à l'écran (il n'écrit que sur le port série) : son démarrage sur matériel réel n'est pas encore constaté. Page française et page anglaise.
- **Fiches mises à jour** sur les versions taguées : Basalte 0.6.6, Galet 0.3.0, Jaspe 0.41.3, Géode 0.5.1, Ardoise 0.3.1, Obsidienne 0.2.9, Onyx 0.13.0 ; titres et liens des releases corrigés.
- **Basalte** : la note de sécurité de son README (usage après libération dans le noyau, versions 0.6.2 à 0.6.10 à ne pas employer, correction en 0.6.11 pas encore publiée sous tag) est reprise dans sa fiche.
- **Onyx** : deux relectures indépendantes ont trouvé des défauts, tous corrigés ; la fiche garde « aucun audit publié ».
- **Galet** : binaire de 222 208 octets, le décompte de scénarios QEMU est retiré, faute de chiffre relu pour la 0.3.0.
- Version 1.3.2 affichée dans le pied de page.

## 1.3.1 — 2026-12-11 · « Le menu de Galet en bleu-vert »

- **Captures de Galet remplacées** par celles de la 0.3.0 (menu sombre et menu clair, copiées telles quelles depuis le dépôt de Galet, au format PNG) : le logo de Silex figure en regard de son entrée, l'accent est bleu-vert.
- **Mention de l'ancien accent orange retirée** de l'introduction de « Ce qui marche », en français comme en anglais ; légende et texte alternatif relus.
- **Fiche Galet** : version 0.3.0, release v0.3.0 « Le logo de Silex en regard de son entrée », binaire de 222 208 octets sous le plafond de 320 Kio. Le décompte de scénarios QEMU de la 0.2.0 est retiré, faute de chiffre relu pour la 0.3.0.
- Version 1.3.1 affichée dans le pied de page.

## 1.3.0 — 2026-12-11 · « Les pierres d'abord »

- **Accroche** : les neuf pierres deviennent le sujet : logos à 96 px (Silex à 128 px au cœur) posés sans tuile sur un socle de leur teinte, nom et rôle dessous ; titre ramené à 6 rem ; l'encadré « En construction » devient une ligne d'état sous un filet. Sur téléphone, les pierres arrivent dans le premier écran, juste après la phrase.
- **Rôle sous chaque nom** (demande de l'utilisateur) : Silex Système, Basalte Kernel, Galet Amorceur, Jaspe Interface, Pyrite Compilateur, Géode Applications, Ardoise Fichiers, Obsidienne Coffre, Onyx Cryptographie (en anglais System, Kernel, Bootloader, Interface, Compiler, Applications, Files, Vault, Cryptography), dans le lien de chaque tuile, dans les fiches, dans le schéma d'architecture, dans la feuille de route et dans le pied.
- **Fiches** : logo à 80 px sur une tuile taillée du voile de la pierre ; état et version en tête, avec le losange plein, à moitié ou vide ; release et liens collés en bas, alignés d'une fiche à l'autre ; liens en boutons de 44 px ; rustty en dixième carte, en pointillés, parce que ce n'est pas une pierre.
- **Où en est Silex** : « ce qui marche » en carte pleine à filet d'encre, « ce qui ne marche pas encore » en contour seul ; puces en losanges.
- **Dessiné, pas construit** : maquettes et décisions dans un cadre en pointillés sur le fond de la page, chaque décision marquée du losange vide, pour qu'on ne prenne jamais une maquette pour Silex.
- **Rendus de Jaspe refaits** depuis Jaspe 0.40.0 (palette des pierres) : la vitrine relancée depuis le tag, la planche des widgets prise à sa référence ; plus d'orange chez Jaspe, seul le menu de Galet 0.2.0 le garde, et la page le dit.
- **Faits relus** : Basalte 0.6.7, jalons 1.1 à 1.6 clos et relus, jalon 1.7 (`init`) ouvert, release v0.6.6 ; Jaspe 0.40.0, release v0.40.0.
- **Navigation** : barre d'une ligne sur téléphone (menu qui défile de côté), cibles de 44 px, ancre active sans script (`:target-current`, sinon la section atteinte par un lien), langue séparée d'un filet.
- **Schéma** : plus de défilement de côté sur téléphone ; textes grossis pour rester lisibles réduits.
- **Feuille de route** : un rail relie les sept étapes, seule l'étape en cours est pleine ; états moins gras.
- **Fabrication** : deux colonnes au lieu de quatre, pour des citations moins hachées. **Pied** : rangée des neuf pierres.
- **Détails** : sélection, barres de défilement et `accent-color` aux couleurs du site, césure en français et en anglais, appui des boutons, feuille d'impression (toujours en clair, sans barre ni fonds, adresses des liens écrites).
- **Contrastes** : 132 couples recalculés (dont le texte des liens de fiche au survol), aucun échec ; minimum 3,27:1 en clair, 3,53:1 en sombre, pour des bordures.
- **Poids** de l'accueil : 291 Kio contre 273 (+18 Kio : 7 Kio de CSS, 6 de HTML, 7 pour les nouveaux rendus de Jaspe, plus détaillés).

## 1.2.0 — 2026-12-11 · « Neuf pierres et leurs logos »

- **Logos des pierres** : les neuf fichiers SVG validés le 2026-12-11 (Silex, Basalte, Galet, Jaspe, Pyrite, Géode, Ardoise, Obsidienne, Onyx) servis tels quels depuis `logos/`, copiés à l'octet près de `design/logo/` du dépôt de Jaspe (sommes SHA-256 identiques, contrôlées par `outils/verifier.py`) ; jamais redessinés, recolorés ni déclinés par thème. Le logo de Silex remplace l'ancien éclat à étincelle orange dans la barre, comme icône de l'onglet (`favicon.svg` retiré) et sur la page 404 ; chaque fiche porte le logo de sa pierre.
- **Accroche refaite** : plus de silex frappé ni d'étincelle orange. La rangée des neuf pierres, Silex au milieu, chacune menant à sa fiche ; au chargement, les pierres se posent l'une après l'autre, et rien ne bouge sous `prefers-reduced-motion`. `site.js` retiré : le site n'a plus de JavaScript.
- **Palette harmonisée** (piste B de la charte) : accent bleu-vert du galet (`#65D0DC`, encre claire `#00717A`, bord de bouton à l'encre pour tenir 3:1 en clair) ; thème sombre aux gris froids inchangés ; thème clair sur le gris chaud du silex (`#F9F6F3`, `#E7E4E1`, texte `#1E1C1A`). Teintes par pierre tirées de leur logo : Silex n'est plus orange (`#71604E` / `#C7B3A0`), Obsidienne n'est plus rose (`#272E38` / `#9DA5B1`), Onyx ajouté. Contrastes recalculés : 112 couples, aucun sous 4,5:1 pour le texte ni sous 3:1 pour les bords (minimum 3,27 en clair, 3,53 en sombre, bordure forte sur la bande).
- **« Neuf pierres, un système »** : fiche d'**Onyx**, la couche cryptographique commune (Rust seulement, aucun code C, version 0.2.0, release v0.2.0 « Le sceau »), dite telle quelle : aucun audit publié, ni d'Onyx ni des crates qu'il enveloppe à leurs versions employées, audit exigé avant toute 1.0. Onyx dans le schéma d'architecture et dans « Qui dépend de qui » (seule Obsidienne l'emploie aujourd'hui).
- Versions relues à la tête de chaque dépôt : Silex 0.11.1, Basalte 0.6.5 (bannière série à 0.6.5), Jaspe 0.38.0 (release v0.38.0), Obsidienne 0.2.1 (jalon O.1 clos, release v0.2.1, cryptographie venue d'Onyx). **Corrections** : Ardoise est à 0.2.2, format v1 (la 1.1.0 disait 0.3.0 et format v2, qui n'étaient pas committés) ; citations d'Ardoise (96 tests, 107 champs mutés) et de Basalte (« cible de 1 µs manquée et assumée ») recopiées de leur README actuel.
- **Décidé, pas construit**, dit comme tel : lanceur d'applications plein écran à grandes icônes SVG (touche Silex, bouton-logo), sélecteur Alt-Tab, effets visuels (transparence, flou, micro-effets 3D, animations) seulement avec le futur rendu sur carte graphique, premier bureau sans effets ; un logo par pierre, le même partout. Les rendus de Jaspe et les captures de Galet, réels, portent encore l'accent orange d'avant : la page le dit.
- Image de partage refaite avec les logos ; README (logos, palette, changer un logo) et `LICENSE` (logos) à jour ; pages française et anglaise.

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
