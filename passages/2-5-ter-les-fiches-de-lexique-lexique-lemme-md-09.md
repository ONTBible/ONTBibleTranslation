# 2.5 ter Les fiches de lexique — `lexique/<lemme>.md`

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.5 ter Les fiches de lexique — `lexique/<lemme>.md` », partie 9. Empreinte de la section : `656aef84e4d6cab1`. Régénérer : `python3 knowledge/decouper.py`.*

En pratique : **écrire la scène plutôt que la proposition.** Mettre le lecteur
là où l'on se tenait — l'atelier du Mishkan, la porte de la ville, le poids
d'une pierre dans la main. Le contraste avec le français vient *ensuite* et sert
la scène ; il ne la remplace pas. Ne jamais écrire « dans l'ontologie hébraïque,
exister c'est occuper une fonction » : montrer une chose qui n'existe pas encore
faute d'emploi, et laisser le lecteur le voir.

**Le balisage y vaut comme partout ailleurs** : `**terme**` pour un
intraduisible — il devient un lien vers sa fiche, et c'est ainsi que les fiches
se tiennent entre elles —, `==...==` pour l'accentuation, `*italique*` pour une
translittération. Le gras d'insistance reste interdit ici comme dans le corps :
il promettrait une fiche qui n'existe pas.

**Une fiche cite la Bible avec les mots de l'ONT** — décision de l'auteur du
30 décembre 2026, au sélecteur : « Oui, reprendre l'ONT ». Un verset que l'ONT
a traduit se cite dans sa traduction, au mot près ; un verset qu'elle n'a pas
encore traduit suit le glossaire du §3 (« la Voûte » pour **řāqīaʿ**, et non
« l'étendue »). La règle vaut aussi pour les ḥuqqot. Trois précisions :

- le mot dont la fiche parle reste en hébreu, à la place du mot français ;
- un intraduisible déclaré au §2.5 reste en hébreu, même si le verset, écrit
  avant, dit encore le français ;
- une fiche qui a besoin du mot à mot le donne ==et dit que c'en est un== ; une
  citation de la Septante traduit le grec, non l'hébreu.

Mesuré ce jour-là sur *Genèse* 1-19 : 395 citations reprenaient déjà l'ONT, et
environ 1 560 passages étaient à relire.

**Ce qui n'est pas trouvé est dit.** Une fiche dont le nom ne retombe sur aucun
lemme n'atteint aucun lecteur. Le pipeline la signale dans son rapport, section
« Fiches sans entrée de glossaire », plutôt que de la laisser tomber.
