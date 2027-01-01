# `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre

*Passage engendré — ne pas éditer. Source : `sources/README.md`, section « `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre », partie 3. Empreinte de la section : `5829964397733167`. Régénérer : `python3 knowledge/decouper.py`.*

Le codex Nitriensis (027, *Évangile de Luc*, VIIe siècle selon Münster) vient de l'édition de
Tischendorf, 1857, dans le domaine public. C'est un palimpseste (du grec *palin*, « de nouveau », et
*psaō*, « gratter ») : vers l'an 900, un scribe syriaque a effacé ce *Luc* à l'éponge pour copier
un livre de Sévère d'Antioche par-dessus. Tischendorf a lu le grec sous le syriaque, et imprime
86 pages de texte. Chacune a été lue à l'œil par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 17 lignes sur 4 305 différaient, dont deux par une lettre : tranchées sur l'image ;
- 370 lignes où les deux lecteurs s'accordaient contre le texte attendu, revues sur l'image :
  aucune lettre fausse, ce sont les graphies du scribe ;
- une soixantaine de graphies que Tischendorf confirme dans sa préface : elles y sont ;
- le passage qu'il annonce au bas de chaque page, comparé à nos versets.

`027-tischendorf-1857.txt` garde la lecture ligne par ligne, avec la table des chapitres et les
nombres de la marge. À savoir en lisant les versets :

- le scribe ne sépare pas les mots : ==les espaces sont de nous==, les lettres sont les siennes ;
- il saute trois passages parce que deux phrases finissent pareil, et son œil passe de l'une à l'autre : *Luc* 7:20,
  14:27, et la fin du fils qui revient, 15:20-21. Une main du IXe siècle environ a remis ce dernier dans la marge ;
- il n'a pas *Luc* 22:43-44, l'ange et la sueur comme du sang. Le papyrus P75 et le codex Vaticanus ne
  l'ont pas non plus ;
- entre les pages conservées, le texte est perdu, non omis : une ligne `"omis":true` ne se pose
  que là où la page continue.

==On ne lit pas soi-même un parchemin abîmé.== Essai du 1er janvier 2027 sur une page de 0261,
lue à l'aveugle puis comparée à Birmingham : une ligne sur sept à peu près juste, et des
erreurs qui ressemblaient à du vrai grec. On cherche d'abord une édition.

Le 1er janvier 2027 : 306 manuscrits, 90 747 versets. Chaque verset de plus de 25 lettres a
été confronté au même verset du SBLGNT et du texte byzantin ; une vingtaine seulement ne leur
ressemblent pas, et ce sont des variantes, des fragments trop courts ou un autre découpage.
