# 2.5 ter Les fiches de lexique — `lexique/<lemme>.md`

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.5 ter Les fiches de lexique — `lexique/<lemme>.md` », partie 2. Empreinte de la section : `656aef84e4d6cab1`. Régénérer : `python3 knowledge/decouper.py`.*

**Pourquoi dans la fiche, et pas au §2.5.** Le §2.5 est une liste
d'==intraduisibles== : y déclarer `wayomer` ferait d'`amar` un intraduisible, et
lui ferait perdre son rendu « formuler » que le §3.1 fixe. ==Les deux registres
doivent rester séparés== — ce qui se traduit, et ce qui se touche.

La fiche, elle, ==sait mieux que quiconque quelles formes lui appartiennent==.
L'information y vit avec le mot, se relit et se corrige comme le reste, et
n'engage aucun statut.

**Ce que ça produit.** Le lecteur touche `wayomer` dans une translittération de
niveau 3 et arrive sur la fiche d'`amar`. Sans cette déclaration il ne touche
rien — le mot reste lisible et ==inerte==.

**Et ce qu'on ne fait pas, délibérément.** ==Aucune résolution morphologique.==
Le pipeline ne devine pas une racine à partir d'une forme, et la raison n'est
pas la difficulté mais ==le mode d'échec== : une règle qui se trompe ne rend pas
le mot inerte, elle le rend ==touchable vers la mauvaise fiche==. Le lecteur
arrive ailleurs sans que rien ne le lui dise. Une déclaration exacte est un gain
permanent ; une devinette est une substitution silencieuse.

**Chaque pluriel a sa fiche — décision de l'auteur du 31 décembre 2026.** Ses
mots : *« je veux des fiches aussi pour les pluriels, même si ce sont des fiches
plus courtes, et dans la fiche évidemment un renvoi vers le singulier »*, puis
*« dans les fiches singuliers un renvoi aussi vers le pluriel »*. Le lecteur qui
touche **nashim** apprend d'abord ce que ce pluriel montre, et va de là au
singulier.

- ==La fiche du pluriel est courte== : ce que la forme a de particulier, un ou
  deux versets, puis `## Le singulier`, qui ouvre sa fiche. Un duel se traite
  de même.
- ==La fiche du singulier== porte `## Le pluriel`, qui ouvre l'autre.
- ==Chacune déclare ses formes.== Les formes du pluriel, construites et avec
  suffixe, quittent les `## Formes` du singulier et le §2.5 : une forme déclarée
  en deux endroits envoie à la mauvaise fiche ou n'ouvre rien.
- ==Le numéro de Strong reste au singulier.== La Source du pluriel écrit
  `— · נָשִׁים`, puis « Pluriel de 802 · *ʾishshāh*. »

**Une fiche déclare aussi ce qui l'identifie.** Décision de l'auteur du
11 septembre 2026. Après les ==Formes==, une section ==Source== porte deux
choses, et rien d'autre :

    ## Source

    559 · אָמַר

À gauche le ==numéro de Strong== du lemme, nu. À droite ==sa forme absolue en
hébreu==, celle du dictionnaire — non une forme fléchie, que les Formes portent
déjà.
