# Le vis-à-vis grec de Tōlədōth ʾĀdām wə-Ḥawwāh — premier jet à relire

*Établi le 24 décembre 2026 par la session des langues sources, pour la relecture
du Vault. Rien n'est publié : la table attend que le pipeline et les deux apps
sachent la lire.*

Gloire a décidé, le 24 décembre 2026 au sélecteur : « Oui, avec
l'avertissement ». Le lecteur voit le grec de l'*Apocalypse de Moïse*
(Tischendorf 1866, saisie de l'Online Critical Pseudepigrapha), et la phrase sur
les témoins médiévaux reste affichée au-dessus.

## Ce que la table dit

`sources/vis-a-vis/grc-tischendorf/toledot-adam-ve-chavah.json` donne, pour
chaque verset ONT et dans l'ordre de la liseuse, le chapitre grec qui raconte la
même chose — ou `null`.

==Le vis-à-vis est un chapitre entier, jamais un verset.== Le grec de l'OCP n'a
pas de versets : chacun de ses 43 chapitres est un seul bloc. L'app écrira
« chapitre N du grec » au-dessus du texte, pour que le lecteur ne croie pas lire
le grec exact de son verset.

**106 versets, 46 vis-à-vis, 60 vides.**

## Les trois règles suivies

Elles viennent du Vault :

1. une ligne seulement si notre verset ==raconte la même chose== que le chapitre
   grec — un thème commun ne suffit pas. Dans le doute, pas de ligne, et le cas
   va dans la liste ci-dessous ;
2. ce qui vient du latin ou d'une expansion n'a pas de vis-à-vis. Le tableau des
   seize événements de `stratigraphie-motifs.md` dit d'où vient chaque bloc ;
3. le grec a été lu lui-même, dans le fichier épinglé (sha256 `b5e20471…`) — pas
   les couches anglaise et française de l'OCP, versées sans relecture.

## Unité par unité

| unité | versets | vis-à-vis | pourquoi |
|---|---|---|---|
| 1 — l'expulsion et le monde alourdi | 7 | aucun | le monde alourdi vient du latin (*Vita* 1-4) ; le grec 1 fait aller Adam à l'orient et compte dix-huit ans, ce que l'unité ne raconte pas |
| 2 — le retour vers la présence | 9 | aucun | la **təshūvāh**, la **təvīlāh** et la seconde approche viennent du latin (*Vita* 4-10) |
| 3 — Qayin, Hèvèl et Shéth | 7 | 4 | ¹ → 1 (les deux naissances) · ⁴ → 3 (le meurtre) · ⁶ → 4 (Shéth) · ⁷ → 5 (les fils et les filles) |
| 4 — la maladie et le rassemblement | 9 | 6 | ¹ ³ ⁴ ⁵ → 5 · ⁶ → 7 (la mort entrée par nous) · ⁹ → 9 (l'envoi vers le Jardin) |
| 5 — la quête du remède et la bête | 12 | 12 | ¹⁻³ → 10 · ⁴ → 11 · ⁵⁻⁶ → 12 · ⁷⁻¹¹ → 13 · ¹² → 14 |
| 6 — le témoignage de Ḥawwāh | 27 | 14 | voir ci-dessous |
| 7 — la charge d'ʾĀdām à Shéth | 12 | aucun | la charge et la vision de la **mèřkāvāh** viennent du latin (*Vita* 25-29, 49-50) |
| 8 — la mort et l'ensevelissement | 10 | 4 | ⁵ → 36 · ⁷ → 38 · ⁸⁻¹⁰ → 40 |
| 9 — la mort de Ḥawwāh | 6 | 5 | ¹⁻⁴ → 42 · ⁵ → 43 |
| 10 — les tablettes de Shéth | 7 | aucun | les tablettes viennent du latin (*Vita* 49-50) |

**L'unité 6**, où l'ONT suit *Bə-řéʾshīth* 3 plus que le grec :

    ¹ → 15     Ḥawwāh ouvre son récit devant ses enfants
    ⁵ ⁶ → 17   le serpent l'interroge, elle répond
    ⁷ ⁸ ⁹ → 18 « vous ne mourrez pas », les yeux ouverts, l'arbre regardé
    ¹³ → 20    les feuilles de figuier
    ¹⁴ ¹⁵ → 22 la venue d'ʾĔlohīm, ils se cachent
    ¹⁶ ¹⁷ ¹⁸ ²⁰ → 23   « où es-tu ? », la nudité, « le serpent m'a induite »
    ²⁶ → 30    « voilà, mes enfants » — la clôture du récit

## Les cas laissés vides, et pourquoi — à trancher par le Vault

**Un verset qui court sur deux chapitres grecs.** La table ne porte qu'un
chapitre par verset. Je les ai laissés vides plutôt que d'en choisir un :

| verset | chapitres | ce qui les sépare |
|---|---|---|
| 6:¹⁰ | 19 et 21 | Ḥawwāh mange en 19, ʾĀdām en 21 |
| 6:¹¹ | 20 et 21 | ses yeux à elle en 20, ceux d'ʾĀdām en 21 |
| 6:¹² | 20 et 21 | la **kāvōd** perdue : elle la dit en 20, lui en 21 — ==le centre du livre==, que la feuille d'introduction cite à « 20:1 ; 21:6 » |
| 6:²² | 24, 25, 26 | trois sentences, trois chapitres |
| 6:²⁵ | 28 et 29 | les **kəřuvīm** en 28, le renvoi en 29 |

==6:¹² est le cas qui compte.== Si le Vault veut qu'il ait un vis-à-vis, il faut
choisir 20 (sa voix à elle, qui témoigne) ou demander à iOS d'admettre deux
chapitres. Ma recommandation : 20, puisque c'est Ḥawwāh qui parle.

**Un fait voisin, mais pas le même récit :**

| verset | candidat | pourquoi vide |
|---|---|---|
| 4:² | 5 | dans le grec ce sont les enfants qui ne savent pas ce qu'est la douleur, pas ʾĀdām |
| 4:⁷ | 5 | « je retourne au sol » n'est pas dit ; le grec dit seulement « avant que je meure » |
| 6:² | 20 | le grec dit la gloire au moment où elle est perdue, non l'état d'avant |
| 6:³ | 7 ou 17 | le don des arbres et l'interdit sont dans une bouche, non racontés |
| 6:⁴ | 16 | le grec met « le plus avisé des bêtes » dans la bouche de l'adversaire, qui flatte le serpent — scène que l'ONT n'a pas reprise |
| 6:¹⁹ | 23 | ʾĀdām y accuse Ḥawwāh devant elle, non devant ʾĔlohīm |
| 6:²⁷ | 30 | l'exhortation du grec (« gardez-vous d'abandonner le bien ») n'est pas la nôtre |

**La mort d'ʾĀdām (8:¹⁻⁴).** Le grec la raconte comme la sortie du corps et la
montée de l'esprit (32-37) : la scène que la feuille d'introduction écarte. Un
vis-à-vis montrerait au lecteur, sous « il descendit au **Shəʾōl** », le texte
même que l'ONT a refusé. Je les laisse vides. Le « tu es terre et tu retourneras
à la terre » du grec (41) est dit à la sépulture, pas à la mort.

## Les vis-à-vis acceptés avec une réserve

À relire en priorité : le récit est le même, un détail diffère.

- 3:⁷ → 5 : le chapitre s'ouvre sur les trente fils et trente filles, puis passe
  à la maladie, que l'unité 4 raconte ;
- 5:⁷ → 13 : l'arrivée au Jardin est la même ; les **kəřuvīm** et l'épée sont de
  l'ONT ;
- 6:¹³ → 20 : « nous cousîmes » ; en grec, elle seule ;
- 6:¹⁴ → 22 : la venue d'ʾĔlohīm ; le grec la fait annoncer par la trompette de
  Mīkhāʾél ;
- 6:²⁰ → 23 : « le serpent m'a induite » est mot pour mot, mais en grec c'est
  ʾĀdām qui demande « qu'as-tu fait ? » ;
- 8:⁵ → 36 : les luminaires obscurcis ; le grec les met dans la scène de la
  montée, et les sept jours viennent du latin ;
- 8:⁷ → 38 : Mīkhāʾél et les envoyés auprès du corps ;
- 8:⁸ → 40 : le lin ; en grec, ce sont les envoyés qui enveloppent ;
- 9:⁵ → 43 : en grec, trois envoyés l'ensevelissent « là où était le corps de
  Hèvèl » — le même lieu.

## Ce qui reste à faire

- le Vault relit chaque ligne et tranche les cas ci-dessus ;
- le pipeline apprend la table (iOS), puis iOS et Android ;
- j'importe le grec (`sources/grc-tischendorf/`) et j'inscris le témoin au
  manifeste, sous le nom que le lecteur lira : « Apocalypse de Moïse — le grec
  de Tischendorf » ;
- ==rien ne part sur `lambda-corpus` avant le signal d'iOS==, sans quoi les
  épreuves des deux apps rougissent.
