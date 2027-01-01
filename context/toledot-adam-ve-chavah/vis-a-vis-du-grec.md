# Le vis-à-vis grec de Tōlədōth ʾĀdām wə-Ḥawwāh

*Établi le 24 décembre 2026 par la session des langues sources, relu le même
jour par le Vault contre le grec lui-même. Rien n'est publié : la table attend
que le pipeline et les deux apps sachent la lire.*

Gloire a décidé, le 24 décembre 2026 au sélecteur : « Oui, avec
l'avertissement ». Le lecteur voit le grec de l'*Apocalypse de Moïse*
(Tischendorf 1866, saisie de l'Online Critical Pseudepigrapha), et la phrase sur
les témoins médiévaux reste affichée au-dessus.

## Ce que la table dit

`sources/vis-a-vis/grc-tischendorf/toledot-adam-ve-chavah.json` donne, pour
chaque verset ONT et dans l'ordre de la liseuse, le chapitre grec qui raconte la
même chose — ou `null`.

==Le vis-à-vis est un chapitre entier, jamais un verset.== Le grec de l'OCP n'a
pas de versets : chacun de ses 43 chapitres est un seul bloc. L'app écrit
« chapitre N du grec » au-dessus du texte, pour que le lecteur ne croie pas lire
le grec exact de son verset.

**106 versets, 59 vis-à-vis, 47 vides** (recompté dans la table le 1er janvier 2027).

## Les trois règles suivies

Elles viennent du Vault :

1. une ligne seulement si notre verset ==raconte la même chose== que le chapitre
   grec — un thème commun ne suffit pas. Dans le doute, pas de ligne ;
2. ce qui vient du latin ou d'une expansion n'a pas de vis-à-vis. Le tableau des
   seize événements de `stratigraphie-motifs.md` dit d'où vient chaque bloc ;
3. le grec se lit lui-même, dans le fichier épinglé (sha256 `b5e20471…`) — pas
   les couches anglaise et française de l'OCP, versées sans relecture.

Et une quatrième, née de la relecture : ==un verset qui court sur plusieurs
chapitres prend celui qui raconte son premier geste==, ou celui de la voix qui
parle. Il reste vide si aucun ne l'emporte.

## Unité par unité

| unité | versets | vis-à-vis | lignes |
|---|---|---|---|
| 1 — l'expulsion et le monde alourdi | 7 | aucun | vient du latin (*Vita* 1-4) ; le grec 1 fait aller Adam à l'orient et compte dix-huit ans, ce que l'unité ne raconte pas |
| 2 — le retour vers la présence | 9 | aucun | la **təshūvāh**, la **təvīlāh** et la seconde approche viennent du latin (*Vita* 4-10) |
| 3 — Qayin, Hèvèl et Shéth | 7 | 4 | ¹ → 1 · ⁴ → 3 · ⁶ → 4 · ⁷ → 5 |
| 4 — la maladie et le rassemblement | 9 | 5 | ¹ ³ ⁴ ⁵ → 5 · ⁹ → 9 |
| 5 — la quête du remède et la bête | 12 | 12 | ¹⁻³ → 10 · ⁴ → 11 · ⁵⁻⁶ → 12 · ⁷⁻¹¹ → 13 · ¹² → 14 |
| 6 — le témoignage de Ḥawwāh | 27 | 18 | ¹ → 15 · ⁵⁻⁶ → 17 · ⁷⁻⁹ → 18 · ¹⁰ → 19 · ¹¹⁻¹³ → 20 · ¹⁴⁻¹⁵ → 22 · ¹⁶⁻¹⁸ ²⁰ → 23 · ²⁵ → 29 · ²⁶ → 30 |
| 7 — la charge d'ʾĀdām à Shéth | 12 | aucun | la charge et la vision de la **mèřkāvāh** viennent du latin (*Vita* 25-29, 49-50) |
| 8 — la mort et l'ensevelissement | 10 | 4 | ⁷ → 38 · ⁸⁻¹⁰ → 40 |
| 9 — la mort de Ḥawwāh | 6 | 5 | ¹⁻⁴ → 42 · ⁵ → 43 |
| 10 — les tablettes de Shéth | 7 | aucun | vient du latin (*Vita* 49-50) |

Le Vault n'a pas relu les unités 1, 2, 7 et 10 contre le latin : pour elles, il
s'appuie sur la stratigraphie.

## Les vis-à-vis acceptés avec une réserve

Le récit est le même, un détail diffère. Ils restent dans la table.

| verset | chapitre | la réserve |
|---|---|---|
| 3:⁴ | 3 | les parents trouvent Hèvèl déjà tué : le meurtre n'est pas raconté, et le sang qui crie n'y est pas |
| 3:⁷ | 5 | le chapitre s'ouvre sur les trente fils et trente filles, puis passe à la maladie, que l'unité 4 raconte |
| 5:⁷ | 13 | l'arrivée au Jardin est la même ; les **kəřuvīm** et l'épée sont de l'ONT |
| 6:⁷ | 18 | le grec ne dit pas « vous ne mourrez pas » : il dit μὴ φοβοῦ, « n'aie pas peur » |
| 6:¹⁰ | 19 | « je pris de son fruit, et j'en mangeai » y est presque mot pour mot ; le don à ʾĀdām est en 21 |
| 6:¹¹ ¹² | 20 | ἀπηλλοτριώθην ἐκ τῆς δόξης μου — la **kāvōd** perdue, et sa honte, dans sa voix à elle ; la voix d'ʾĀdām est en 21 |
| 6:¹³ | 20 | « nous cousîmes » ; en grec, elle seule |
| 6:¹⁴ | 22 | la venue d'ʾĔlohīm ; le grec la fait annoncer par la trompette de Mīkhāʾél |
| 6:²⁰ | 23 | « le serpent m'a trompée » est mot pour mot, mais en grec c'est ʾĀdām qui demande « qu'as-tu fait ? » |
| 6:²⁵ | 29 | le verset raconte d'abord le renvoi ; les **kəřuvīm** sont en 28 |
| 6:²⁶ | 30 | le grec conclut « comment nous avons été trompés », et non pourquoi ʾĀdām meurt |
| 8:⁷ | 38 | Mīkhāʾél et les envoyés auprès du corps |
| 8:⁸ | 40 | le lin ; en grec, ce sont les envoyés qui enveloppent |
| 9:¹ ² | 42 | la demande d'être ensevelie auprès de lui y est ; le rassemblement des enfants n'y est pas |
| 9:⁵ | 43 | trois envoyés l'ensevelissent « là où était le corps de Hèvèl » — le même lieu |

## Les versets laissés vides, et pourquoi

**Ils disent le contraire du grec.**

- 4:⁶ — notre ʾĀdām dit « ce n'est pas un ennemi du dehors » ; au chapitre 7,
  c'est justement l'ennemi qui donne le fruit, ἔδωκεν δὲ αὐτῇ ὁ ἐχθρός.

**Ils viennent du latin, ou d'une scène que l'ONT écarte.**

- 8:¹⁻⁴ — le grec raconte la mort comme la sortie du corps et la montée de
  l'esprit (32-37), la scène que la feuille d'introduction écarte. Un vis-à-vis
  la montrerait sous « il descendit au **Shəʾōl** ». Le « tu es terre » du grec
  (41) est dit à la sépulture, non à la mort ;
- 8:⁵ — les sept jours de ténèbres viennent du latin ; au chapitre 36, les
  luminaires pâlissent devant « la lumière de l'univers », dans la scène de la
  montée.

**Aucun chapitre ne l'emporte.**

- 6:²² — trois sentences, trois chapitres (24, 25, 26).

**Un fait voisin, mais pas le même récit.**

| verset | candidat | pourquoi vide |
|---|---|---|
| 4:² | 5 | dans le grec ce sont les enfants qui ne savent pas ce qu'est la douleur, pas ʾĀdām |
| 4:⁷ | 5 | « je retourne au sol » n'est pas dit ; le grec dit seulement « avant que je meure » |
| 6:² | 20 | le grec dit la gloire au moment où elle est perdue, non l'état d'avant |
| 6:³ | 7 ou 17 | le don des arbres et l'interdit sont dans une bouche, non racontés |
| 6:⁴ | 16 | le grec met « le plus avisé des bêtes » dans la bouche de l'adversaire, qui flatte le serpent — scène que l'ONT n'a pas reprise |
| 6:¹⁹ | 23 | ʾĀdām y accuse Ḥawwāh devant elle, non devant ʾĔlohīm |
| 6:²⁷ | 30 | l'exhortation du grec (« gardez-vous d'abandonner le bien ») n'est pas la nôtre |

Les autres versets vides sont des commentaires du récit (3:⁵, 6:²¹, 6:²⁴…) ou des
détails que le grec n'a pas (3:², 3:³, 6:²³, 8:⁶, 9:⁶).

## Ce qui reste à faire

- le pipeline apprend la table (session « question ios/ipados/macos »), puis
  iOS et Android ; la direction d'écriture suit la langue du témoin ;
- le grec est importé dans `sources/grc-tischendorf/`, et le témoin s'inscrit
  au manifeste sous le nom que le lecteur lira : « Apocalypse de Moïse — le grec
  de Tischendorf » ;
- ==rien ne part sur `lambda-corpus` avant le signal d'iOS==, sans quoi les
  épreuves des deux apps rougissent.
