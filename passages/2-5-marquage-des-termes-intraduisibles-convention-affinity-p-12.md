# 2.5 Marquage des termes intraduisibles — convention Affinity Publisher

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.5 Marquage des termes intraduisibles — convention Affinity Publisher », partie 12. Empreinte de la section : `e6a450a4a6c36ca1`. Régénérer : `python3 knowledge/decouper.py`.*

Restent en italique : une phrase hébraïque citée (trois mots ou plus), le titre
d'un livre, les consonnes d'une racine (*q-d-sh*), le nom d'une lettre ou d'une
forme de grammaire (*piel*), et, dans une fiche, le mot dont elle est la fiche.

Ce que ça étend : « intraduisible » n'est plus le critère du gras. Un mot que
l'ONT traduit (*bāřāʾ*, « orchestrer ») s'ouvre lui aussi quand le texte
l'écrit en translittération. Le gras d'insistance, lui, reste interdit.

**`**...**` est EXCLUSIVEMENT réservé aux mots translittérés** — jamais pour l'emphase (mettre en valeur une phrase, un mot ordinaire ou un titre), **y compris dans les feuilles d'introduction et les notes** : le gras déclencherait à tort le style « Transliteration » d'Affinity au copier-coller, et l'app afficherait le mot en or, touchable, ouvrant une fiche de lexique vide. Pour l'emphase ordinaire, utiliser l'italique `*...*` ; pour une **accentuation**, voir §2.5 bis.

**Jusqu'où porte cet interdit — écrit le 8 septembre 2026, parce qu'il ne
l'était pas.** La règle vaut pour ==ce qui est distribué== : le corps des
traductions, les gloses, les notes de bas de section, les feuilles
d'introduction, et les fiches de `lexique/`. Elle ne vaut pas pour les documents
de travail du dépôt — ce `CLAUDE.md`, `SYNCHRONISATION.md`, les plans, les
rapports —, où le gras d'insistance reste permis.

Le motif n'est pas une tolérance, c'est ==la raison d'être de l'interdit==. Les
deux dégâts qu'il prévient sont mécaniques : Affinity applique son style au
copier-coller, et l'app affiche le mot en or et le rend touchable. ==Un fichier
qui ne passe ni dans l'un ni dans l'autre ne peut produire ni l'un ni l'autre.==

**Une exception, et elle est le vrai périmètre.** Ce qui compte n'est pas le
fichier, c'est ==ce qui fabrique un lemme==. Les entrées de glossaire de ce
document sont lues par le pipeline et émises vers `dist/` : un gras d'insistance
posé ==à l'intérieur d'une entrée== y devient un terme émis, donc un mot d'or
sans fiche. Dix-neuf l'ont été et ont été convertis le 25 août 2026 — c'est le
seul endroit de ce fichier où la règle mord, et elle y mord entièrement.

==Mesuré, et non déduit.== Deux témoins plantés le 8 septembre 2026, un dans une
puce du §2.5 et un dans une case du §3, puis une construction :
