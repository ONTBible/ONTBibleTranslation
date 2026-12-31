# Le slavon du Ḥăzōn ʾAvřāhām, transcrit de Tikhonravov (1863)

Le livre ne survit qu'en slavon d'église, et aucune édition libre n'existait sous
une forme lisible par une machine. Le 31 décembre 2026, Gloire a demandé que tout
texte dont l'ONT se sert soit récupéré dans sa langue. Celui-ci a donc été
transcrit d'après les images.

## La source

Николай Тихонравов, *Памятники отреченной русской литературы*, tome I,
Saint-Pétersbourg, 1863, p. 32-78. Domaine public. Exemplaire de la Bayerische
Staatsbibliothek : <https://archive.org/details/10224165bsb>. Dans le PDF, la page
imprimée *n* est la *n* + 20ᵉ.

| fichier | manuscrit | pages |
|---|---|---|
| `silvestre.txt` | recueil de Sylvestre, parchemin, XIVᵉ s. S'arrête au chapitre 31 | 32-53 |
| `volokolamsk.txt` | *Palaea* du monastère de Volokolamsk (MDA 549), XVᵉ s. Texte retouché, mais complet | 54-77 |

## La forme

- `== 36 ==` ouvre une page ; une ligne imprimée fait une ligne ; `# ` marque les
  titres de l'éditeur ; `[2]` est un appel de note, et les notes suivent `---`.
- `⟦6⟧` ouvre un chapitre. Cette division en 32 est moderne : elle n'est pas dans
  les manuscrits. Elle suit Box et Kulik jusqu'à 31 ; 32 est celui de Box, là où
  Kulik continue 31.
- Les parenthèses sont de Tikhonravov : un mot de trop dans le manuscrit.
- Titla et lettres suscrites sont gardés. L'imprimeur les pose à une lettre près :
  leur place exacte n'est pas sûre.

`scripts/importer-le-slavon-de-chazon-avraham.py` en tire `sources/cu-silvestre/`
et `sources/cu-volokolamsk/`. ==Une faute de lecture se corrige ici==, puis on
relance le script.

## Comment elle a été contrôlée

Deux lectures complètes, faites séparément sur les mêmes images, puis comparées
mot à mot : 12 034 mots, 34 écarts, dont une douzaine portaient sur une lettre.
Chacun a été tranché en agrandissant la ligne.

==La limite== : les deux lectures viennent du même modèle. Une erreur commune aux
deux ne se verrait pas. Aucun slaviste n'a relu ce texte.

Points tranchés ou incertains :

- p. 33, l. 12 : l'imprimé porte « мн » là où l'on attend « ми » ; gardé ;
- p. 35, l. 5 : « собравꙑ », к et в étant presque pareils dans ce caractère ;
- p. 54, l. 9 et p. 70, l. 9 : la suscrite est un г (« желѣꙁнаго », « евгоу »), lue
  aussi р ;
- p. 72, l. 19 : un titlo sans raison d'être sur « ва », gardé ;
- p. 38 : la deuxième note est numérotée 3 dans l'imprimé ; gardé.

## Ce que le slavon porte, pour nos noms

| fiche | Sylvestre | Volokolamsk |
|---|---|---|
| Merumath | марумафъ, une fois маруматъ | мароумафъ |
| Nahon | нарицена, faute que l'éditeur corrige | нахона |
| Fandana | фанданꙑ сурьскꙑꙗ (génitif) | фондалы |
| Gūř | гуръ | гоуръ |
| Barisat | варисатъ | варисатъ |
| Zucheus | ꙁухе ; à l'instrumental ꙁухсемъ, corrigé ꙁухеемъ | ꙁоухъ ; ꙁухиемъ |
| Joavon | о авонѣ | иѡаувоу |
| Yahōʾél | наоилъ (p. 38), илоилъ (p. 39), і҃аоилъ (p. 43) | альтеꙁе, аолъ, иоаилъ |
| Tèřaḥ | ферана, фара, тера | фара |
| Hāřān, le frère | ора, арона | нахора ѿца твоего : « Nāḥōř ton père » |
| Azazel | аꙁаꙁилъ | аꙁаꙁилъ |

*Oron*, que notre texte écrit d'après Box, est « арона » dans l'édition de 1863.

## Le vis-à-vis

`sources/vis-a-vis/cu-silvestre/` et `cu-volokolamsk/` : le chapitre slavon en face
de chaque verset des trois **pāřāshiyyōth** écrites. Sont vides les versets que le
manuscrit n'a pas :

- Sylvestre : 1:36-38 (« n'est-il pas plutôt l'**ʾĔlohīm** de ses **ʾĕlohīm** ? »),
  2:44-49 (l'argent de Joavon, l'arbre de Barisat), 2:62 (« j'appelle le soleil plus
  digne ») ;
- Volokolamsk : 2:70-71 (« non pas ceux-ci… qui donc est-il ? »).

Quand une nouvelle **pāřāshāh** est écrite, les deux tables s'allongent.
