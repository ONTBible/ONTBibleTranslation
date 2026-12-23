# 2.5 ter Les fiches de lexique — `lexique/<lemme>.md`

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.5 ter Les fiches de lexique — `lexique/<lemme>.md` », partie 6. Empreinte de la section : `d8d5e17356963f05`. Régénérer : `python3 knowledge/decouper.py`.*

==Il ne dispense pas de regarder.== Un taux dit ce qu'une méthode vaut en
moyenne ; il ne dit pas si ce cas-ci est le mauvais. La forme dérivée se lit
avant d'être écrite, et la fiche déclare qu'elle est ==dérivée et non
attestée== — le précédent est celui de **ḥuqqah**, dont la forme de base n'est
portée par aucun verset.

**Garder la lettre des homographes.** Strong avait fondu des mots que l'érudition
a séparés depuis, et les éditions modernes les distinguent par une lettre :
`1254 a` n'est pas `1254 b`. ==C'est une distinction réelle, elle se garde.==

**Toute fiche ouvre par sa prononciation.** ==Avant le titre de section
suivant, avant la scène, avant tout le reste== — parce que c'est la première
chose qu'un lecteur veut savoir d'un mot qu'il ne sait pas dire, et parce que la
translittération ne la lui donne pas (§2.12).

**La rubrique s'écrit depuis le témoin, jamais depuis une règle** — décision de
l'auteur du 23 décembre 2026. `scripts/prononciations.py --ecrire` lit les points
et les accents du mot et produit trois choses :

- ==le mot en syllabes, dit à la française==, celle où l'on appuie en majuscules
  — *ŘOU-aḥ*, *TSÈ-dèq* ;
- ==une ligne par son que le français ne fait pas==, dite par ==le geste de la
  bouche== : « souffler comme pour faire de la buée sur une vitre » vaut mieux que
  « pharyngal sourd » ;
- ==rien d'autre==, sauf une ligne de `NOTES` quand deux mots se confondent.

==Aucune rubrique n'énonce de règle générale.== Les fiches disaient toutes
« accent sur la dernière, qui est la règle générale » : une session l'avait écrit
le 8 septembre sans le mesurer, et **tsèdèq** y était faux. Mesuré sur tout le
témoin : la dernière syllabe porte l'accent dans 75 % des mots, l'avant-dernière
dans 25 %.

==Une fiche de **Shem** la porte aussi==, et pour la même raison — un nom qu'on
ne sait pas dire est un nom qu'on ne dit pas.

**Aucun lecteur ne voit nos règles** — décision de l'auteur du 23 décembre 2026 :
*« ça n'a aucun sens que les users puissent voir (§2.12) »*. Un numéro de section,
le nom de ce fichier, « la règle générale » : rien de cela ne s'écrit dans un
texte lu — unité, glose, note, feuille d'introduction, fiche, ḥuqqah. On écrit ce
que la règle ==dit==, au présent, comme un fait du texte ou un choix de l'ONT :
« l'ONT ne tranche pas », et non « le §4.11 demande de ne pas trancher ».
`scripts/verifier-les-textes-lus.py` le refuse, et la CI le lance.
