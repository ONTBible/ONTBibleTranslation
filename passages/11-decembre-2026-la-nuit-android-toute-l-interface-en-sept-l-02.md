# 11 décembre 2026, la nuit — Android : toute l'interface en sept langues, sous un cliquet

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, la nuit — Android : toute l'interface en sept langues, sous un cliquet », partie 2. Empreinte de la section : `4685ebc2ec49457d`. Régénérer : `python3 knowledge/decouper.py`.*

- **Une table, pas des copies.** `android/interface-strings.json` fait
  correspondre chaque ressource Android à sa clé du catalogue d'iOS, ou à des
  valeurs données par l'assistante iOS (wE:p4) pour un texte propre à
  Android. `scripts/import-ios-strings.py` engendre les `strings.xml` des sept
  langues, pluriels compris, et `--check`, dans le job `Android`, refuse un
  fichier retouché à la main ou en retard sur le catalogue.
- **176 textes** : environ 130 reprennent une clé d'iOS (dont 8 libellés
  alignés sur ceux d'iOS : « Taille », « Gloses », « Thème »…, accord de
  wE:p4) ; 38 sont propres à Android, et leurs valeurs viennent de wE:p4.
  Aucun n'est traduit par nous.
- **Le domaine ne parle plus français.**
  - L'avertissement de statut, la note de fonte, la portée de recherche et
    les mots d'unité sont nommés par la présentation (`features/text`).
  - `LibelleDUnite` reçoit ses mots par un port, `UnitWords`, que les
    épreuves remplissent d'une doublure.
  - « Chapitre N » reste au domaine : il suit la langue du pont, pas celle de
    l'interface.
- **L'hébreu, réglé à la racine.** Chaque valeur insérée est isolée (FSI/PDI) ;
  un ratio, une taille, un interligne le sont de gauche à droite (LRI), d'où
  « 5 / 70 » et non « 70 / 5 ». Les heures et les durées viennent d'ICU et de
  `java.time` (« 7:30 », « 1 h », « 1時間 ») : rien à traduire.
- **Deux alignements sur iOS, visibles** :
  - un résultat de recherche du corps ne porte plus d'étiquette, seule la
    glose en a une ;
  - la recherche vide dit le compte réel (« 5 livres rédigés sur 70 », au
    pluriel juste) au lieu de « quatre sur soixante-dix », faux depuis
    longtemps.

**Le cliquet a appris en route**, chaque fois sur un cas vu et non supposé :
- les textes jamais affichés (`report(`, `require(`…) ;
- les gabarits sans mot propre (`${a} — ${b}`, `%.2f ×`) ;
- le `×`, qui tombe dans la plage des lettres latines ;
- un littéral coupé par des guillemets imbriqués ;
- un mot seul sur sa ligne.

Chaque cas est entré dans le témoin. **Sa limite** : un mot seul passé à un
`enum` (« Parchemin ») lui échappe ; les noms de thème et de couleur ont été
migrés à la main.

Mesuré sur `ONT-Pixel9`, en sombre :
- hébreu, japonais et français sur la Bible, le Compte, les réglages et la
  recherche vide ;
- en hébreu, « 5 / 70 », « 19 pt » et « 1.74 × » s'affichent dans l'ordre.

Tests, lint et compilation passent.
