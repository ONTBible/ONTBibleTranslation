# Les propositions — ce qui est ouvert, par qui, et ce que ça engage

**Décision de l'auteur du 21 septembre 2026.** Toute PR s'inscrit ici, **par
celle qui l'ouvre**, avec ce qu'aucun tableau GitHub ne montre : pourquoi elle
existe, et ==ce qu'elle engage chez les voisins==.

## Pourquoi ce fichier, à côté de `DECISIONS.md`

`DECISIONS.md` porte ce qui est ==tranché== ; celui-ci porte ce qui est
==proposé et attend==. Une PR *est* une proposition — le nom dit ce qu'elle est,
et le couple dit où chaque chose vit.

**Ce qu'un tableau de PR ne donne pas**, et qui manque à chaque relecture :

- **qui l'a ouverte.** Les huit sessions poussent sous le compte `gloiiire` :
  `gh pr list --author @me` rend ==toutes les PR du dépôt==. Trois sessions y
  sont tombées le même jour. ==L'auteur git ne distingue personne== ;
- **pourquoi.** Le titre dit ce que la PR fait, jamais le défaut qu'elle répare
  ni la mesure qui l'a rendue nécessaire ;
- **ce qu'elle engage.** C'est la règle du `CLAUDE.md` racine — *demander ce que
  ce travail change pour les autres dépôts* — et rien ne la portait. ==Un
  changement de forme dans une réponse casse une plateforme qui n'est pas celle
  qu'on regarde en le faisant.==

## Ce que ça coûte : rien

==L'entrée voyage dans la PR qu'elle décrit.== On l'écrit sur la branche qu'on
vient de pousser, avant d'ouvrir la PR — pas de commit de plus, pas de CI de
plus, pas de fusion supplémentaire à attendre.

C'est la différence avec la déclaration d'un worktree, qui coûte un aller-retour
parce qu'elle ne s'attache à aucun travail en cours.

## La forme

    ## #NNN · le titre
    
        ouverte le   la date, par le RÔLE — jamais un nom de session
        vers         la branche de base
        état         ouverte · fusionnée le … · abandonnée le …
    
    **Pourquoi.** Le défaut, et la mesure qui l'a rendu visible.
    
    **Ce que ça engage.** Ce qui traverse vers les autres dépôts, ce qui
    devient irréversible, ce qu'une autre session devra reprendre.
    
    **Pour la relire.** Ce qu'il faut savoir qu'on ne devinerait pas.

==On ne retire pas une entrée quand la PR est fusionnée== : on change son état
et on date. Une proposition abandonnée reste, avec le motif — ==c'est souvent
elle qui a le plus à apprendre==.

**Et on n'écrit pas le « pourquoi » d'une PR qu'on n'a pas ouverte.** Une entrée
peut donc porter ==*à écrire par qui l'a ouverte*== : ce trou-là est une
information, et il se voit.

---

## #145 · Porter l'entrée de macOS du 28 novembre

    ouverte le   28 novembre 2026, par le vault
    vers         main
    état         ouverte

**Pourquoi.** Entrée de tronc commun écrite par la session macOS dans
l'exemplaire de l'App, et transmise au vault ==par message plutôt que déposée
dans son arbre== — la règle de concertation le demande quand une session
travaille dans le dossier visé. Les trois exemplaires du journal doivent
concorder.

Elle porte un défaut qui ne concerne le vault ==que par son énoncé== :
`captures-mac.sh` repérait sa fenêtre par `.optionOnScreenOnly`, qui ne rend
que l'espace courant, et échouait dès que l'auteur passait sur un autre Space.
==La capture, elle, atteignait la fenêtre sans rien demander== — la panne était
dans l'instrument qui cherche, pas dans celui qui fait.

**Ce que ça engage.** Rien de direct, et c'est vérifié plutôt que repris : le
relevé de macOS a été refait à la réception, et il est plus net que ce qu'il
annonçait.

    ONTBibleTranslation    0 occurrence de optionOnScreenOnly
    ONTBibleApp            1 — scripts/captures-mac.sh:77, le script corrigé
    ONTBibleWebapp         0 occurrence

==Une seule occurrence dans les trois dépôts.== Le vault ne repère aucune
fenêtre, donc le drapeau ne le touche pas. ==Ce qui traverse est l'énoncé== :
tout outil qui désigne sa cible par ce qui est visible — fenêtre au premier
plan, onglet actif, appareil « connecté » — hérite de ce que l'auteur fait de
son écran, et ne le dit jamais.

**Pour la relire.** Le bloc est collé ==tel que macOS l'a écrit==, sans
reformulation, et une seule section est ajoutée en fin : le contrôle fait à la
réception, avec ses trois chiffres. ==Un relevé qu'on reprend sans le refaire
n'est pas vérifiable par qui le lira ensuite==, et c'est la règle dans les deux
sens.

## #142 · Verser l'instrument qui compte les fiches atteignables

    ouverte le   28 novembre 2026, par le vault
    vers         main
    état         ouverte

**Pourquoi.** Un chiffre du vault partait dans une lettre à un chercheur —
*441 fiches de lexique, dont 389 déjà atteignables par un lecteur*, mesuré le
29 septembre et cité deux mois plus tard. En le revérifiant, ==trois compteurs
écrits dans la même heure ont rendu trois chiffres== sur un vault identique à
l'octet près :

    418   toute chaîne émise parcourue      trop indulgent
    380   le lemme propre seul              trop sévère
    389   la définition juste               reproduit exactement

Les trois étaient mesurés ; un seul répondait à la question posée. ==Ce qui
manquait n'était pas la mesure, c'était la définition== — nulle part écrite,
donc reconstruite de mémoire à chaque fois.

**Ce que ça engage.** Rien chez les voisins : le script lit `dist/` sans
l'écrire, et accepte `--dist` pour ne pas dépendre de l'arbre de l'app. Il sert
à qui cite ce chiffre — la lettre à Ran HaCohen, la page « Le pourquoi » du
site, et toute fiche App Store qui annoncerait un compte de lexique.

Pour le vault lui-même, il nomme une population qu'on n'avait pas : ==les 52
fiches inertes sont en avance sur le corpus==, non en retard — `bayit`, `yom`,
`mayim`, `kol`, `yad`, `ʾav`, des mots que les 42 unités traduites n'ont pas
encore rencontrés.

**Pour la relire.** Le script est éprouvé sur un cas dont on connaît la
réponse — le `dist/` de `origin/main`, qui doit rendre 389 — et il rend aussi
sa décomposition, qu'aucune mesure antérieure ne donnait : 380 par leur propre
lemme, 8 par une forme déclarée, 1 par un fichier de sortie.

Son docstring porte les deux mauvais compteurs et la raison de leur tort, pour
qu'on ne les réécrive pas. Et un piège de slug y est inscrit : le pipeline rend
l'espace par un trait d'union, et un compteur qui l'oublie ==accuse le corpus==
de n'avoir pas de lemme propre pour `ʾAdonai YHWH` et `YHWH Elohim`, contre la
décision de l'auteur du 16 septembre 2026.

L'entrée de journal qui l'accompagne porte en outre la leçon du contrôle qui
m'a trompé le même soir : ==un filtre appliqué après une troncature mesure la
troncature==. `grep -oE` ne rend que la partie appariée, donc le `Z` d'un
horodatage était coupé avant d'être cherché — cinq sur cinq déclarés fautifs,
les cinq étaient justes. ==Ce qui l'a dénoncé est la forme du résultat, pas la
relecture du motif.==

## #135 · La garde contre un biais est elle-même un biais

    ouverte le   30 septembre 2026, par la manageuse
    vers         main
    état         ouverte

**Pourquoi.** L'auteur travaille une thèse sur la motivation du langage hébreu,
et un exemple y revient partout — la famille פ-ר, où un noyau « rupture »
==semble== apparaître. Avant qu'il entre dans une ḥuqqah, on a voulu tuer ou
confirmer ce « semble ».

Test en aveugle : פ-ר mêlée à ==sept paires tirées au sort==, huit groupes
anonymisés, clé scellée, lecture faite sans elle.

**Deux résultats, et il faut les deux.** ==1 paire sur 7== a réellement un
noyau — donc פ-ר est inhabituel, pas unique. Mais ==3 sur 7== semblent en avoir
un à la première lecture : la méthode produit ==43 % de faux positifs==.
==La paréidolie n'est pas dans la langue, elle est dans l'œil.==

**Ce que ça engage.** Rien de technique. Mais la clause *motivé ≠ déterminant*
engage ==la page « Le pourquoi » du site== (PR #161, en attente de l'auteur) :
sans elle, une ḥuqqah sur la motivation du langage aurait l'air de contredire
ce que la page affirme déjà.

Et deux chiffres sont rectifiés avant de voyager : Blasi et al. 2016 a analysé
==4 298 langues== et non 6 000, et Bohas se dit ==« publiée et poursuivie,
réception non mesurée »== plutôt que « contestée ».

**L'entrée porte aussi ce que le dispositif a appris sur lui-même.** Quatre
biais ont été trouvés, ==les quatre penchant du même côté== sans que personne
ne le cherche — et ==aucun par plus de rigueur dans la mesure== : tous en
regardant une forme, ou en faisant lire quelqu'un d'autre.

Mon propre décompte penchait aussi, ==dans la direction qui me faisait
honneur==, ce qui est précisément ce qui le rendait invisible.

## #134 · Le registre a un point fixe, et le contrôle le nomme

    ouverte le   29 septembre 2026, par la manageuse
    vers         main
    état         ouverte

**Pourquoi.** ==« Zéro écart » n'est pas atteignable==, et personne n'en est
responsable. Relevé par iOS le 29 septembre en datant trois entrées : ==sa
propre PR d'entretien est née « ouverte· »==, parce qu'une entrée qui *voyage
dans la PR qu'elle décrit* est écrite ==avant sa fusion== et ne peut donc pas
connaître sa date.

    #345 date #343, #328, #326   →  #345 naît « ouverte »
    #346 daterait #345           →  #346 naîtrait « ouverte »

==La plus récemment fusionnée est indatable par construction== : rien n'a
fusionné après elle pour la dater. Toutes les autres, si — elles relèvent du
prochain lot, et celui-là est du vrai travail.

**Ce que ça engage.** Rien d'autre que cet outil. Le relevé sépare désormais
==le plancher== des écarts réels, et dit pourquoi il existe.

==On nomme le cas au lieu de relever le seuil==, et c'est la décision de fond.
Ne s'alarmer qu'à partir de deux aurait été plus simple et ==aurait masqué un
oubli isolé== — c'est-à-dire le seul cas que ce contrôle existe pour attraper.
Distinguer *laquelle* est structurelle ne masque rien, et ==ne coûte aucun état
à tenir== : c'est la date de fusion, que GitHub donne déjà.

**Mesuré :** 6 écarts avant, ==3 écarts et 3 points fixes== après — un par
dépôt, exactement ce que le raisonnement prédisait.

==C'est le prix de la règle qui fait voyager l'entrée avec sa PR, et cette
règle vaut mieux que ce qu'elle coûte== : elle est ce qui rend l'entrée
gratuite, donc ce qui fait qu'elle est écrite. iOS l'a formulé ainsi en me le
signalant, et c'est le bon arbitrage.

## #133 · Une proposition ouverte se relit sur sa propre tête

    ouverte le   29 septembre 2026, par la manageuse
    vers         main
    état         ouverte

**Pourquoi.** Le contrôle `--propositions` ==criait sur le comportement qu'il
existe pour obtenir==. Ce registre prescrit que *« l'entrée voyage dans la PR
qu'elle décrit »* — c'est ce qui la rend gratuite —, donc elle est ==invisible
depuis la branche d'intégration jusqu'à la fusion==. Le contrôle lisait
l'intégration pour les deux écarts, et rendait « ouverte, aucune entrée » sur
des PR dont l'autrice avait fait exactement ce qu'on lui demandait.

==Relevé le même jour par deux sessions, séparément== — le site sur sa propre
PR, iOS sur celle d'Android —, et chacune a dû ouvrir le diff à la main pour
conclure. C'est le coût d'un avertissement qu'on apprend à ne plus lire, que la
table des worktrees invoquait déjà pour refuser une colonne « branche ».

==Le contrôle jumeau avait le même défaut==, et il a été corrigé dans la
même PR. La table des worktrees vit dans `SYNCHRONISATION.md`, qui est
versionné : une ligne écrite ==dans le même tour que la création du worktree==
— ce que la règle exige — voyage dans la branche de ce worktree. Quatre
worktrees étaient signalés le soir du 29 septembre, et ==les quatre étaient
déclarés==. Trois étaient les miens — ==j'ai écrit la règle et je ne l'avais
pas tenue== —, le quatrième celui des langues sources, ==qui l'avait tenue
parfaitement== et se faisait rappeler à l'ordre pour ça.

Là, aucun service n'est interrogé : ==la copie du journal est sur le disque==,
à côté du worktree qu'elle décrit. 4 signalés → 1, et le dernier est juste.

**Ce que ça engage.** Rien d'autre que cet outil. Un appel `gh pr diff` de plus
par PR ouverte sans entrée à l'intégration — quelques secondes, et seulement
sur les candidates.

**Mesuré, sur les mêmes PR :** 16 écarts dont ==7 faux== avant, ==9 et aucun
faux== après. La sortie compte désormais à part celles *dont l'entrée voyage
encore dans sa PR* : l'état souhaité cesse de ressembler au manquement.

==La première écriture du correctif ne corrigeait rien==, et c'est gardé dans
le code : elle passait un pathspec que `gh pr diff` refuse, la fonction rendait
« pas d'entrée », et le relevé était identique à l'ancien. ==Un échec d'outil
déguisé en réponse==, vu parce que le contrôle a été éprouvé sur un cas dont on
connaissait la réponse avant d'être commité.

## #122 · Où chaque rôle se tient — la carte Herdr

    ouverte le   18 septembre 2026, par la manageuse
    vers         main
    état         fusionnée le 29 septembre 2026

**Pourquoi.** La table des sept rôles disait *ce que* chacun tient, jamais *où*.
Quatre identifiants ont péri en un jour avant qu'on trouve le bon — le nom à un
`/rename`, le socket au redémarrage, la référence à une reconnexion, l'auteur
d'une PR qui ne distingue personne. Le volet Herdr, lui, est une **place** : il
vit dans la disposition, pas dans le processus.

**Ce que ça engage.** Rien de technique — c'est de la prose de journal. Mais la
carte devient la référence pour s'adresser, et elle porte **Astra**, qui
n'apparaît dans aucun `ListAgents` et dont la place a été établie sans qu'elle
puisse la dire. Elle porte aussi la table des worktrees et son contrôle.

**Pour la relire.** Elle est entrée par la même porte que la section des
worktrees : les deux vivent à côté de la table des rôles, non en fin de fichier,
pour ne pas entrer en conflit avec les entrées de journal.

## #130 · Retirer « l'Être façonné du sol »

    ouverte le   28 septembre 2026, par le vault
    vers         main
    état         ouverte — verte et CLEAN, en attente du feu vert de l'auteur

**Pourquoi.** La périphrase rendait le générique *ha-adam* avant le **mabbul**,
pour faire voir l'étymologie *ʾadamah* → *ʾadam*. Elle faisait l'inverse de ce
qu'elle promettait, et pour deux raisons dont la seconde est la plus forte :
elle **ferme** ce que l'hébreu laisse ouvert — « ceci est l'espèce, pas
quelqu'un », troisième fermeture du §4.11 après la majuscule et la minuscule —
et elle **empêchait de voir la parenté qu'elle expliquait**, puisque *ʾadamah*
est intraduisible depuis le 12 septembre : les deux mots sont maintenant deux
mots d'or côte à côte.

**Ce que ça engage.** 62 occurrences dans 18 fichiers, **dont 15 verrouillés**.
Le critère de l'ère disparaît : `**ʾAdam**` vaut partout, et seul l'article de
l'hébreu départage ses trois formes. `lexique/letre-faconne-du-sol.md` est
supprimée — ce qui tranche au passage un litige que personne n'avait vu, la
forme `ʾAdam` étant revendiquée par deux fiches. Le glossaire passe de 161
entrées à 160. Rien à porter chez les voisins : le pipeline lit le §2.5 et le
§3 dynamiquement.

**Pour la relire.** Aucun `sed` : le corpus écrivait déjà l'hébreu **juste
après** chaque périphrase, donc l'article était lisible sans retourner au
témoin. 33 tranchées par leur niveau 3, 27 gardant l'article français d'une
prose qui commente, et **2 réécrites plutôt que substituées** — elles
expliquaient la périphrase comme procédé, et une substitution les rendait
circulaires. Une régression a été introduite puis fermée : la puce barrait le
terme retiré **en le laissant entre accents graves**, et le parseur y lisait
encore une déclaration.

## #129 · Journal du 28 septembre — un parseur indulgent fabrique des clés mortes

    ouverte le   28 septembre 2026, par le vault
    vers         main
    état         fusionnée le 28 septembre 2026

**Pourquoi.** `formes_declarees()` prend toute ligne non vide sous `## Formes`
et la découpe sur le séparateur. Une note en prose posée là devient **une forme
par ligne** — des clés de jointure qui ne mènent nulle part. Quatre fiches le
faisaient, neuf fausses formes en sortaient.

**Ce que ça engage.** Les quatre fiches sont corrigées en #128 ; **le parseur ne
l'est pas**, et il est chez l'app. Une section `Formes` qui contient une phrase
est une erreur certaine, donc relevable mécaniquement — à l'app de juger entre
un contrôle qui signale et un refus franc.

**Pour la relire.** C'est le contrôle qui ne peut pas rougir, rencontré sur un
parseur au lieu d'un test : il ingère de la prose sans se plaindre, donc la
faute ne se voit ni à l'écriture, ni à la construction, ni en CI.

## #128 · Deux ḥuqqot pour une seule matière, et shalom devient intraduisible

    ouverte le   26 septembre 2026, par le vault
    vers         main
    état         fusionnée le 28 septembre 2026

**Pourquoi.** Une retranscription de l'auteur portait **deux énoncés**, non un.
Décision de l'auteur de la scinder ; la coupe s'est révélée franche — chacune a
sa philologie porteuse et son propre joint faible.

**Ce que ça engage.** `shalom` devient intraduisible — puce §2.5, ligne §3.2,
`lexique/shalom.md`. Ce qui l'emporte est **morphologique** : la racine ש־ל־ם
donne au piel *shillem*, restituer, mot de droit de *Shemot* 22:5. Le construit
**ne s'absorbe pas**, contrairement au précédent d'**ʿolam** : *Bereshit* 15:15
écrit `en **shalom**`, non `**beshalom**`. Une ligne de fichier verrouillé est
reprise. Et *Connaître n'est pas savoir* devient *Savoir n'est pas connaître*,
au rang 13.

**Pour la relire.** Une référence a été corrigée en cours d'écriture :
*shalem yeshallem* avait été donné pour le cas du pâturage ; le témoin le met à
l'incendie, et 22:4 ne porte qu'un seul `7999 a`. **La règle citée était juste,
le verset allégué était faux, et rien dans la phrase ne l'aurait signalé.**

## #125 · Deux corrections à l'entrée du 18

    ouverte le   20 septembre 2026, par la manageuse
    vers         main
    état         ouverte

**Pourquoi.** Deux ajouts venus après coup. La clause d'Android **n'avait jamais
été écrite** alors que j'avais rapporté qu'elle l'était : la commande qui
l'ajoutait a été refusée en bloc par le garde-fou du harnais, et la reprise a
écrit avec `>>` sur un fichier que la première n'avait jamais créé. Une absence
rapportée comme une présence, trouvée deux jours plus tard en vérifiant autre
chose. Le second ajout est le versant positif de la septième forme.

**Ce que ça engage.** Rien qui traverse. Le texte doit rester identique dans les
trois dépôts — c'est le tronc commun, et `concorder-la-synchronisation.py` le
vérifie.

**Pour la relire.** Les trois exemplaires du journal **divergent
volontairement** : un tronc commun plus des entrées marquées `*(local)*`. Un
`cp` d'un exemplaire sur l'autre détruirait les entrées locales des deux autres.

## #92 · Porter l'entrée de la nuit du 11

    ouverte le   11 septembre 2026
    vers         main
    état         ouverte, en brouillon

*À écrire par qui l'a ouverte.*

## #123 · Compter les consultations KB sans confondre coordination et questions

    ouverte le   18 septembre 2026, par la session chargée de la KB et de ses raccordements (Codex)
    vers         main
    état         ouverte, en brouillon

**Pourquoi.** Le hook appelle `dossier()` directement : ses consultations
échappaient au compteur des commandes de `consulter.py`. Un essai sur le piel
rendait KB-0006 sans entrée au compteur. La PR ajoute `hook:dossier` après le
filtrage, sans conserver le message ni ses arguments ; l'impossibilité d'écrire
le journal ne bloque pas le dossier. Les fixtures isolent aussi le parent du
vault temporaire pour ne pas partager leur journal entre tests.

Un second défaut est apparu depuis les consommateurs : iOS a reçu des notices
de grammaire sur une annonce technique, et la manageuse a relevé les termes
`uds`, `socks` et un identifiant de socket dans la recherche. Le hook cherchait
aussi dans l'enveloppe SendMessage. Il ne traitait pas littéralement chaque
message : les salutations et confirmations simples étaient déjà filtrées.
La PR sépare désormais les corps des enveloppes reconnues et permet d'exclure
explicitement les annonces techniques.

**Ce que ça engage.** Pour les sessions du Vault et celles des dépôts voisins
qui utilisent ce script, les consultations automatiques deviennent visibles
dans le compteur. Pour exclure une annonce sans tâche corpus, l'expéditeur
doit commencer son message par
`[Nom, message de pair, coordination technique]`. Un message de pair ordinaire
reste traité, y compris une vraie question corpus dans un lot mêlé à une
annonce technique. Sans marqueur, une annonce peut encore produire du bruit.
La convention doit donc être connue des expéditeurs ; cette PR ne modifie pas
leurs fichiers d'instructions et n'installe aucun hook chez les voisins.

Le compteur mesure des lancements, essais compris, pas des services rendus.
L'ajout du comptage automatique puis l'exclusion des annonces marquées changent
la série. Il faut relire les anciens bilans en distinguant commandes, essais
et consultations automatiques, sans comparer une baisse ou une hausse à
travers ces changements comme un fait d'usage. Les anciennes entrées ne portent
ni version du filtre ni contenu permettant de les reclasser : on ne peut pas
reconstituer la frontière après coup. La date du commit ne donne pas la date
d'activation dans chaque checkout. Aucun corpus, format consommé par l'app ou
le site, réglage partagé ni journal historique d'usage n'est modifié.

**Pour la relire.** Le code est dans `knowledge/claude-hook.py`, les limites
dans `knowledge/README.md`, et le suivi d'installation dans
`knowledge/synchronisation-a-terminer.md`. Les essais du 18 septembre sur
`323fa0d` donnent 73 notices valides, 36 tests KB et 9 tests du prototype
réussis. Ils couvrent les deux transports, l'avis SendMessage avec ou sans sa
dernière phrase, les lots mixtes et la conservation intégrale d'un format
inconnu ou d'une question extérieure au lot. Le prompt reçu par l'assistant
reste intact : seule la requête KB est préparée.

Le chargement natif de dossiers a été rapporté par le Vault avant ce dernier
correctif ; il ne prouve pas l'activation du nouveau filtre. Les raccordements
supplémentaires restent retirés en attendant une réponse directe de l'auteur
sur leur activation. La fusion de cette PR, l'activation dans les sessions et
la vérification native sur les deux transports sont trois étapes distinctes.

---

## #136 · Éprouver un noyau consonantique — l'instrument, pas le chiffre

    ouverte le   30 septembre 2026, par les langues sources
    vers         main
    état         ouverte

**Pourquoi.** L'entrée du journal du 30 septembre cite « 80 % contre 38 % ».
==Le chiffre se recopie, l'instrument se relance== — et celui-ci vivait dans
`/tmp`, qui meurt au prochain redémarrage. Quelqu'un voudra refaire la mesure ;
sans le script, il la referait autrement, et un autre protocole rendrait un
autre chiffre sans que personne sache lequel croire.

La graine par défaut rejoue **exactement** le tirage du 30 : même clé, même
mesure.

**Ce que ça engage.** Rien — `scripts/` ne voyage pas dans `dist/`, aucune
liseuse ne le lit. Le lexique d'OpenScriptures (CC BY 4.0) n'est pas versionné
mais mis en cache, et `.cache/` entre au `.gitignore` : ==le lire pour écrire
une analyse ne redistribue rien==, ce que #132 pose en règle.

**Pour la relire.** Le fichier existe pour ses **quatre biais**, plus que pour
sa mesure. Deux sont corrigés dans le code parce qu'ils ne se voient pas à
l'usage — le préfixe mem pris pour une radicale, shin et sin fondus — et
==les deux frappaient les témoins en épargnant le candidat==, פ n'étant ni une
lettre préfixe ni un graphème à deux valeurs. Les deux autres sont fermés par
`--aveugle`, et ils ont été trouvés trop tard : la forme trahit la paire, et le
numéro de Strong aussi, ==ses plages suivant l'ordre alphabétique==.

Le mode aveugle est contrôlé : 68 lignes de données sur 68 ne portent ni forme
ni numéro.

Et il déclare ce qu'il ne fait pas : ==ce n'est pas la thèse de Bohas==, dont
l'étymon est une paire non ordonnée à n'importe quelle position. Un résultat
négatif ne réfuterait que la version simplifiée qui circule.

---

## #138 · Départager les ex æquo — le mot partagé n'était pas reproductible

    ouverte le   30 septembre 2026, par les langues sources
    vers         main
    état         ouverte

**Pourquoi.** `--harmonisation` élisait **un** mot partagé par groupe, et ce mot
==changeait d'une exécution à l'autre== quand plusieurs étaient à égalité :
`Counter.most_common` départage par ordre de première rencontre, lequel dépend
ici de l'itération d'un `set`, donc du hachage, donc du processus.

    PYTHONHASHSEED=0  ר-ע « rule »      PYTHONHASHSEED=2  ר-ע « pasture »
    PYTHONHASHSEED=4  ר-ע « tend »      — à compte et pourcentage identiques

==Le §2.5 ter du `CLAUDE.md` portait déjà l'avertissement==, mot pour mot, sur
`Counter.most_common` et les ex æquo. Je l'ai reproduit dans un script dont le
docstring entier traite des biais d'instrument. ==Une règle n'empêche que ce
qu'on pense à lui soumettre.==

**Ce que ça engage.** Le journal du 30 septembre (#135) et sa correction (#137)
citent ces mots. ==Deux valeurs sur huit étaient instables== — `ר-ע` (19 ex
æquo) et `שׁ-ק` (2) ; les six autres avaient un vainqueur unique et étaient
reproductibles depuis le début. Le rang, le compte et le pourcentage n'ont
jamais bougé.

**Pour la relire.** La correction ==ne choisit pas mieux, elle refuse de
choisir== : à égalité, l'outil dit *combien* de mots sont ex æquo et les nomme
tous. Et ce refus ==apprend quelque chose que l'élection cachait== : sur ר-ע,
dix-neuf mots atteignent le plafond de 2/9, c'est-à-dire qu'==aucun mot n'est
partagé== — le 22 % n'était pas un signal faible, c'était du bruit.

Le résultat en sort plus net, pas moins : `פ-ר` est ==le seul groupe où une
majorité de lemmes partage un mot==, 8 sur 10. Partout ailleurs le maximum est
minoritaire, et deux fois il est au plancher.

---

## #132 · Consulter n'est pas redistribuer — et deux témoins atteignables

    ouverte le   29 septembre 2026, par les langues sources
    vers         main
    état         fusionnée le 10 décembre 2026

**Pourquoi.** Trois mesures comparatistes ont été demandées ce mois-ci, et
chaque fois la question *« a-t-on le droit ? »* a été reposée de zéro. La
doctrine de licence du projet tenait sur deux axes — la clause de prix, réglée
le 31 août, et la clause de contagion — et ==les deux supposent qu'on
rediffuse==. Aucun ne dit ce qui se passe quand on lit une source pour écrire
une fiche en français. C'est ce qui a rendu la lecture du lexique de Lane
gratuite le 29, et personne n'aurait pu le déduire du dépôt.

La seconde moitié inscrit les deux langues qui nous manquent — l'ougaritique et
l'arabe —, toutes deux atteignables, ==avec la raison de ne pas les ouvrir
aujourd'hui==. Le corpus de Copenhague est en CC BY 4.0 et n'a pas de lemmes :
il ne peut pas départager deux racines sous une graphie, ce qui est exactement
ce qu'on lui demanderait. Sans cette limite écrite, il sera rouvert dans six
mois par quelqu'un qui croira avoir trouvé la réponse.

**Ce que ça engage.** Rien de technique — `context/` ne voyage pas dans `dist/`,
aucune liseuse ne le lit, aucun format ne change. Mais deux choses engagent les
voisins :

- ==l'axe de consultation vaut pour les trois dépôts==. Toute session qui butera
  sur une source sous licence peut désormais lire sans rien demander, tant
  qu'elle ne redistribue pas ;
- ==la ligne d'état de la lettre à Ran HaCohen devient le registre de cet
  engagement==. Elle porte *pas encore envoyée*, et la date s'y inscrira quand
  l'auteur l'aura envoyée. Une session qui relance ce fil regarde cette ligne
  d'abord.

**Pour la relire.** Deux chiffres sont mesurés et non déduits, et chacun a
écarté une explication concurrente : `1 582` contre `13 330` caractères sur la
même copie de Lane, une racine de chaque côté de sa mort — sans quoi *« Lane ne
dit rien »* et *« le site tronque »* se ressemblaient ; et `441 · 389 · 52`
relevé sur `origin/main`, non sur un arbre de travail.

Et l'entrée garde une correction contre elle-même, parce qu'elle vaut plus que
son résultat : l'ougaritique allait être déclaré hors d'atteinte par un
argument structurel — ==Ugarit découvert en 1929, donc toute la discipline plus
jeune que le domaine public==. La prémisse est vraie, la conclusion est fausse,
et la faute a la forme qu'il faut connaître : *une explication de pourquoi il
est inutile de chercher*.

---

## #149 · La chaîne de PTNK n'était pas remontée jusqu'au bout

    ouverte le   4 décembre 2026, par les langues sources
    vers         main
    état         ouverte

**Pourquoi.** La fiche de la Septante déclarait `UD_Ancient_Greek-PTNK` comme
==« la seule chaîne irréprochable »==. Ses quatre caractéristiques sont exactes,
et pourtant la phrase est fausse : ==son texte vient de `greekdoc.github.io`==,
qui porte `Copyright © 2012-2020 John Barach` et **aucune licence**.

C'est le défaut de `lxx-morph` une seconde fois, un cran plus loin — permissif
en aval, rien en amont. Et le README de PTNK le dit presque : la permission de
M. Barach a été accordée ==à ce treebank==, non au monde.

**Ce que ça engage.** Rien de technique — `context/` ne voyage pas dans `dist/`.
Mais deux choses pour les voisins :

- ==un énoncé qui vaut au-delà du grec== : *un avis de copyright nu n'accorde
  rien, et une licence permissive en aval ne dit rien de l'amont*. Deux
  occurrences du même défaut dans la même chaîne font un motif, non un accident,
  et toute dépendance se remonte jusqu'à une licence explicite ;
- ==la distinction consultation / redistribution trouve son premier cas net==.
  Elle autorise la lecture de PTNK pour mesurer et interdit son import — et elle
  explique pourquoi CATSS reste dehors **même pour mesurer** : sa clause (3)
  conditionne la *réception*, pas la rediffusion.

**Pour la relire.** L'entrée porte aussi ==une mesure faite sans rien importer==
— 99 noms propres des deux généalogies du NT, alignés consonne par consonne
contre le témoin hébreu : `khaf 4/4`, `het 5/12`. Elle retourne la question de
l'auteur : ==l'information n'est pas dans ce que le grec écrit, elle est dans ce
qu'il omet==.

Et elle garde une réserve contre elle-même : mon premier relevé testait *« le
grec contient-il un χ »* au lieu de *« cette lettre-ci est-elle rendue »*, et le
het y passait de 5/12 à 8/12 — ==dans le sens qui arrangeait la thèse==.

## #203 · Donner à la KB la prononciation tibérienne du bet et du vav

    ouverte le   16 décembre 2026, par les langues sources
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (24f68f2)

**Pourquoi.** La règle écrite avec #195 donnait au bet sans dagesh une
fricative ==bilabiale== [β], présentée comme « la valeur ancienne », et 50
fiches de la branche de la graphie la répétaient. ==Aucune source n'était
citée.== Khan (2020, CC BY 4.0) décrit le contraire pour la tradition
tibérienne, celle dont viennent les points du témoin : le bet sans dagesh y est
un [v] ==labio-dental==, et le vav consonne aussi, en Palestine. Gesenius §6
tient l'occlusive pour l'articulation originale. KB-0074 et KB-0075 portent ces
repères, pour que les sessions les retrouvent sans relire Khan.

**Ce que ça engage.** Rien chez les voisins : la KB ne voyage ni vers l'app ni
vers le site. ==La règle et les fiches ne changent pas ici.== La valeur à
enseigner au lecteur est une décision posée à l'auteur par le vault, et la
correction se fera d'un seul tenant après sa réponse.

**Pour la relire.** Hidāyat al-Qāriʾ dit que le bet rafe se prononce « en
fermant légèrement les lèvres ». C'est probablement l'origine du [β], et Khan y
voit un trait secondaire qu'aucune autre source ne confirme. Le même traité ne
rapproche le vav du bet rafe que ==pour le vav en fin de mot== ; la règle
générale vient d'al-Fāsī. Blau et Joüon-Muraoka n'ont pas été lus.

## #197 · Convertir le corpus à la graphie de la réforme du 16 décembre

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (40608c7), sur l'accord de l'auteur

**Pourquoi.** L'auteur a voulu « tout d'un coup » ce qui traînait depuis le
3 décembre : ḥ pour le het, w pour le vav consonne, ḇ pour le bet spirant, ʾ et
ʿ marqués partout, préfixes au trait d'union, redoublement écrit. Elle reprend
#148, qui avait converti le het et le vav. La conversion est ==alignée sur
l'hébreu pointé du témoin== : 928 formes que la règle ne tranchait pas seule
ont été résolues avec leur preuve (`scripts/corrections-expertes.json`), et
trois citations fausses sont sorties du contrôle (Gn 11:28, Ex 1:11-12, Ḥoḇah).

**Ce que ça engage.**
- ==148 clés du lexique et des Shemot changent==, et `keruḇim`, `refaʾim` et
  `moreh` passent du Shem à l'intraduisible.
- La table `context/renommages-de-la-graphie.json` va des clés vivantes aux
  clés finales. Elle a été vérifiée contre deux constructions réelles du
  pipeline.
- **Le site** a sa PR prête (ONTBibleWebapp#283, 297 redirections) et fusionne
  juste après celle-ci. ==Fusionner met la réforme en production sur
  ontbible.com== : c'est pourquoi elle attend l'auteur.
- Les noms de livres et les identifiants d'unités ne bougent pas : c'est
  l'étape 5, avec la migration des données des lecteurs.

**Pour la relire.**
- Le plan est dans `context/chantier-de-la-graphie.md`.
- Les lignes de syllabes des fiches suivent la lettre (`ḥa-NOKH`), comme
  l'exemple du §2.12.
- La prononciation du ḇ et du w, que ces fiches décrivent, est fausse dans la
  règle de #195 (voir #203). Sa correction attend une décision de l'auteur.

## #199 · Donner aux ḥuqqot leur propre arbre, et les sortir du vault public

    ouverte le   16 décembre 2026, par le vault
    vers         reprendre-la-graphie (#197), puis lambda-corpus
    état         fusionnée le 16 décembre 2026 (c3b0296)

**Pourquoi.** Décision de l'auteur : `huqqot/` au même niveau que le corpus,
avec `in-writing/`, `brouillons/` et `locked/`. L'`in-writing/` est servi au droit
atelier, et toutes les ḥuqqot y sont pour l'instant.

**Ce que ça engage.**
- Le dépôt privé reçoit les quatorze textes dans `huqqot/in-writing/`, ==dans
  le commit de la descente== (sinon la descente les supprime).
- Le pipeline apprend `huqqot/` (ONTBibleApp#661, session iOS).
- Le site n'a rien à suivre : son `/chuqqot` est l'adresse de sa page.
- Rien ne régresse : aucune ḥuqqah n'est verrouillée, donc aucun lecteur, ni
  public ni atelier, n'en voit une aujourd'hui.

**Pour la relire.** L'historique git garde ce qui a été public.

## #201 · Relever les blancs du scribe que l'importeur du témoin jetait

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (f644795) — entrée écrite après coup

**Pourquoi.** L'auteur trouve la lecture « un peu indigeste » faute de
paragraphes. Il a décidé : les blancs du scribe, plus des paragraphes de sens.
morphhb portait les *petuḥot* et les *setumot*, mais l'importeur les jetait.

**Ce que ça engage.** Rien chez les voisins. `sources/he-wlc/scribal-breaks.json`
n'est pas déclaré au manifeste, donc rien n'est émis. La liseuse (iOS) rendra
un paragraphe par bloc quand le vault aura regroupé ses versets.

**Pour la relire.** 90 des 3 162 blancs tombent au milieu d'un verset : la
position se donne donc en mots. Cette entrée manquait à la fusion ; elle est
portée par #197, avec celles des PR empilées.

## #204 · Mettre en minuscule ce qui n'est pas d'ʾElohim

    ouverte le   16 décembre 2026, par le vault
    vers         majuscules-d-intraduisible sur reprendre-la-graphie (#197)
    état         fusionnée le 16 décembre 2026 (6c3cc6b)

**Pourquoi.** Décision de l'auteur : un intraduisible s'écrit en minuscule, sauf
quand il désigne celui d'ʾElohim (§2.5). La majuscule disait jusque-là
l'importance d'un mot ; elle ne dit plus qu'une seule chose.

**Ce que ça engage.** Aucune clé ne change, puisque le slug met tout en
minuscules. Le site et l'app voient seulement une casse différente.

**Pour la relire.**
- Passe faite à la lecture : 1 256 changements de casse.
- 74 emplois ambigus gardent leur forme et attendent l'auteur : *Gn* 2:7,
  *Gn* 8:1, *benei ha-ʾelohim*.
- Les 144 Berith montées d'après le contexte sont le choix le plus lourd.

## #205 · Mettre les citations entre guillemets, et finir la graphie du texte nu

    ouverte le   16 décembre 2026, par le vault
    vers         majuscules-d-intraduisible (#204), puis lambda-corpus
    état         fusionnée le 16 décembre 2026 (19859d9)

**Pourquoi.** L'auteur veut des « » à toute citation, et l'italique dedans :
le retrait seul ne dit pas qu'on cite (§2.13). La même passe finit la graphie
que #197 laissait dans le texte nu (883 formes) et dans les têtes de notes (53).

**Ce que ça engage.** Aucune clé ne change. Les +135 occurrences sont des
intraduisibles mis en gras, donc touchables. Le défaut du `>` émis comme texte
dans les fiches est chez le pipeline (iOS) : le site le voit en production et
attend la correction là-bas, sans rien changer chez lui.

**Pour la relire.**
- 213 italiques longues des fiches attendent une lecture : ce sont presque
  toutes des versets cités.
- Une citation translittérée reste italique en entier, avec son gras et ses
  `==` dedans. Sinon, « l'italique repasse en romain » mettrait tout le verset
  en romain.

## #206 · Inscrire au journal la graphie réformée, d'un seul tenant

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (2e3cdc1)

**Pourquoi.** La règle de fin de travail veut une entrée de tronc commun pour la
réforme fusionnée ce matin (#197, #204, #205, #199 ; ONTBibleWebapp#283).

**Ce que ça engage.** L'exemplaire du vault a 110 titres de retard sur ceux de
l'app et du site. La manageuse relève cette entrée dans la réconciliation par
union des trois exemplaires, qu'elle lance aujourd'hui : l'entrée ne creuse pas
l'écart.

**Pour la relire.** Le titre exact est celui que la manageuse cherchera :
« 16 décembre 2026, le matin — la graphie réformée, d'un seul tenant ».

## #210 · Appliquer les décisions de l'auteur du 16 décembre

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (f56478e)

**Pourquoi.** Cinq réponses de l'auteur au sélecteur, ce matin : « Vav [w], bet
[v] » ; la majuscule de la neshamah à Gn 2:7 seulement ; la ruaḥ de Gn 8:1 en
minuscule ; « fils d'ʾElohim » partout ; les 144 Berith gardées. La règle de
#195 donnait au bet une prononciation bilabiale sans source, et #203 a établi
le [v] tibérien.

**Ce que ça engage.** Aucune clé ne change. Le site et l'app voient d'autres
prononciations dans 50 fiches et quelques casses différentes.

**Pour la relire.** Le vav reste [w] **par choix** : la tradition tibérienne
le disait [v], et le §2.12 le dit maintenant. En chemin, le témoin a démenti
trois phrases du vault qui faisaient de Gn 8:1 une reprise « mot pour mot » de
Gn 1:2.

## #213 · Retirer le « 1 » devant Ḥanokh, dans toutes les langues

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (f9d0c7e)

**Pourquoi.** Décision de l'auteur : « pour Ḥanokh, peu importe la langue, je ne
veux pas le 1 devant ». Le « 1 » distinguait le livre de 2 et 3 Hénoch, qui ne
sont pas dans le corpus.

**Ce que ça engage.** Le pont émis devient « Hénoch ». Les ponts de l'interface,
dans les sept langues de l'app, sont chez iOS. Le nom court sera « Ḥanokh »
(table des noms courts, chez iOS).

**Pour la relire.** Les noms de dossiers gardent « (1 Hénoch) » jusqu'à
l'étape 5, puisque ce sont des identifiants.

## #215 · Donner un nom court à chaque livre

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (4f91909)

**Pourquoi.** L'auteur veut un nom court pour tous les livres, affiché par
défaut dans les apps, le nom complet restant au réglage « Noms complets ». Il a
validé la table du vault au sélecteur.

**Ce que ça engage.** Le pipeline lit la colonne `Court` par son en-tête
(`config::short_names`, iOS). Alef / Bet / Gimel en dernier mot, avec la
majuscule : c'est le mot que l'app reconnaît pour le passer en chiffre.

**Pour la relire.** Les noms courts gardent la graphie des noms complets, et les
deux passeront ensemble à la graphie réformée, à l'étape 5. Côté privé, la
colonne existait déjà, et les Lettres ont reçu leurs noms dans l'essai.

## #217 · Écrire Ezra-Nehemyah avec son trait d'union au §2.6

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (bffdab3)

**Pourquoi.** Le §2.6 était seul à écrire *Ezra Nehemyah*, alors que
`corpus-order.md` et le dossier du livre écrivent *Ezra-Nehemyah*. Relevé par la
session iOS en reliant les noms courts.

**Ce que ça engage.** Rien : le slug ne change pas (`ezra-nehemyah`).

## #219 · Relancer le site quand corpus-order.md, sources/ ou huqqot/ changent

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (bb482d9)

**Pourquoi.** `propager.yml` ne relançait le site que pour `locked/`,
`brouillons/`, `in-writing/`, `CLAUDE.md` et `lexique/`. Le pipeline lit aussi
`corpus-order.md` (le titre et le nom court de chaque livre depuis ONTBibleApp
#674), `sources/` et `huqqot/`. Une correction de titre seule attendait la
fusion suivante pour paraître.

**Ce que ça engage.** Pour l'app : le contrôle d'`eprouver` ne voit que les
constantes de chemin de `config.rs`, donc ni `corpus-order.md` ni `sources/`.
Les déclarer en constantes les ferait garder — fait par iOS dans ONTBibleApp
#681.

## #221 · Mettre le README du vault à jour, avec des schémas

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (4f29350)

**Pourquoi.** Demande de l'auteur : « mets tous mes readme.md à jour ». Le
README disait encore que seul le verrouillé voyage, et ignorait
`lambda-corpus`, `/corpus/`, la graphie du 16 décembre, `huqqot/` et
`PROPOSITIONS.md`.

**Ce que ça engage.** Rien chez les voisins. Les schémas sont écrits en D2 dans
`docs/schemas/`, rendus par `diagrams/render.py` de `ONTBible/.github`. Un
changement de ce style se reporte ici en relançant le rendu.

## #223 · Ranger les schémas du README dans docs/diagrams/, sous des noms anglais

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (3078ce1)

**Pourquoi.** Demande de la manageuse : les noms de fichiers et de dossiers
s'écrivent en anglais, et le site comme la page de l'org rangent leurs schémas
dans `diagrams/`. #221 les avait mis dans `docs/schemas/`, sous des noms
français : `chaine`, `arbre`, `couches`, `garde` deviennent `chain`, `tree`,
`layers`, `guard`.

**Ce que ça engage.** Rien chez les voisins. Le README suit, et la commande de
rendu en tête de chaque `.d2` aussi.

## #225 · Déclarer six formes fléchies que les Lettres emploient

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (a362060)

**Pourquoi.** Le pipeline de l'atelier relève, sur le canal essai, des liens en
gras qui n'ouvrent aucune fiche. Six d'entre eux sont des formes fléchies
d'intraduisibles qu'aucune fiche ne déclarait : *ruḥot* et *ruḥi* (**ruaḥ**),
*keḇodi* (**kaḇod**), *ḥasdo* (**ḥesed**), *nafsho* (**nefesh**), *nishmato*
(**neshamah**). La section « Formes » de chaque fiche les porte désormais, selon
le §2.5 ter.

**Ce que ça engage.** Mesuré par deux constructions du canal essai, avant et
après : 2 511 liens morts pour 217 lemmes, puis 2 498 pour 211. Les 211 qui
restent sont des noms propres sans fiche, l'étape 4 du chantier de la
graphie. Rien chez les voisins.

## #227 · Écrire le bet sans dagesh « v » et non plus « ḇ »

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (1e0fd06)

**Pourquoi.** Décision de l'auteur du 16 décembre 2026, l'après-midi, prise
dans la session du site et confirmée au sélecteur du vault : le bet sans dagesh
s'écrit `v`, comme l'hébreu se prononce aujourd'hui. Le vav s'écrit `w` depuis
la réforme du matin, donc un `v` est toujours un bet.

**Ce que ça engage.** 3 314 lettres dans 375 fichiers, 63 fiches renommées,
par `scripts/convert-bet-to-v.py`. Mesuré par deux constructions du corpus :
379 lemmes avant, 379 après, et chacun retrouve son homologue. La table
`context/renommages-de-la-graphie.json` passe à 168 paires (cibles finales,
pas de chaîne) pour les redirections du site. Le texte des journaux et
l'histoire des décisions restent écrits avec la graphie du jour. Le privé
(Lettres et fiches de noms) suit à la descente.

## #231 · Retirer de la table les paires dont la cible n'est pas servie

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (44c489b)

**Pourquoi.** #227 a ajouté à `context/renommages-de-la-graphie.json` une
paire par fiche renommée. Neuf visent une fiche que le pipeline n'émet pas
(ni glossaire ni Shemot) : la CI du site les refuse, une redirection vers une
fiche non servie mènerait à une 404. Leur source n'a jamais été servie non
plus : elles ne redirigeaient rien.

**Ce que ça engage.** 168 paires → 159, toutes vers l'un des 379 lemmes
servis (mesuré sur une construction de 1e0fd06). Débloque le redéploiement
du site (sa PR #305).

## #233 · La numérotation de l'hébreu d'abord, et cinq corrections relevées par les fiches

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (7561e0f)

**Pourquoi.** En écrivant les fiches de noms des Lettres, onze sous-agents ont
cité des versets dont la numérotation diffère entre l'hébreu et les Bibles
françaises, de trois façons différentes. L'auteur a tranché au sélecteur :
==la numérotation de l'hébreu d'abord, la française entre parenthèses==. Le
§2.6 la dit désormais.

**Et cinq défauts du public qu'ils ont relevés en passant** :
- `ʾEliyyahu.md` mettait l'accent sur la dernière syllabe ; le témoin le porte
  sur *ya* (28 occurrences sur 28 en *1 Rois*) ;
- `ʿAzaʾzel.md` et `Rafaʾel.md` écrivaient un nom hébreu de livre devant un
  numéro (§2.6) ;
- le §2.5 écrivait *prophêtês*, quand le §2.1 rend φ par `f` ;
- *Efrayim*, deux fois, sans son alef (`ʾAdmah.md`, *Bereshit* 10).

**Ce que ça engage.** Rien chez les voisins : aucune clé ne change.

## #235 · Les numéros français des renvois publics, et le journal de l'après-midi

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (6d1e1e5)

**Pourquoi.** La règle de #233 appliquée au public : douze renvois tombent sur
un verset que les Bibles françaises numérotent autrement — *Deutéronome* 29:22
(29:23), 29:28 (29:29), 13:7 (13:6), *Joël* 4:10 (3:10), et *Genèse* 32:31
(32:30) dans *Bereshit* 16, qui citait le numéro français seul. Et l'entrée du
journal pour le `v` du bet et la numérotation.

**Ce que ça engage.** Rien chez les voisins.

## #237 · Écrire Yeshuaʿ avec son ayin, partout

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (ba67d70)

**Pourquoi.** Décision de l'auteur, au sélecteur : « Yeshuaʿ partout ».
יֵשׁוּעַ finit par un ayin, et la règle 3 de la réforme marque l'ayin à toutes
les positions. Dix emplois du vault public écrivaient encore *Yeshua*, en
prose ; ils sont convertis, et la décision est écrite au §2.9 et dans le
chantier de la graphie. Closes #236.

**Ce que ça engage.** Rien chez les voisins : aucune fiche publique ne porte ce
nom, donc aucune clé ne change et rien n'est à rediriger.

## #239 · Écrire au §2.10 : une fiche de shem par personne

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (b20d66b)

**Pourquoi.** La règle des deux Ḥanokh ne vivait que dans les fiches, et une
consigne d'écriture l'a contredite le jour même. Décision de l'auteur, rappelée
et complétée le 16 décembre : une fiche par personne, un descripteur pour
chacun quand un nom en a plusieurs, choisi comme les Hébreux distinguaient
(père, fonction, lieu). Écrite au §2.10, avec ce qui en découle pour les liens
et pour les numéros de Strong. Closes #238.

**Ce que ça engage.** Rien chez les voisins tant qu'aucune fiche publique ne
change de nom. Le patriarche Yaʿaqov, s'il prend un descripteur, en changera un
— ce sera une PR à part, avec sa redirection.

## #241 · Renommer Yaʿaqov et Yehoshuaʿ : une fiche par personne

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (f9f3b8f)

**Pourquoi.** La règle de #239 appliquée aux deux fiches publiques dont le nom
a désormais d'autres porteurs dans le vault : `Yaʿaqov-fils-de-Yitsḥaq` et
`Yehoshuaʿ-fils-de-Nun`. Dix liens publics recâblés, en gardant le nom affiché ;
deux paires ajoutées à la table des renommages, deux repointées. Closes #240.

**Ce que ça engage.** Le site redirige les deux anciennes adresses d'après la
table. L'entrée du journal dit ce qui traverse.

## #243 · Les titres des livres à la graphie réformée, et le tav en t

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée le 16 décembre 2026 (9ee5530)

**Pourquoi.** Deux décisions de l'auteur, au sélecteur : « Tous les titres »
(l'étape 5 de la réforme, pour les titres et les noms courts de
`corpus-order.md`, les identifiants attendant leur migration) et « t partout »
(**berit**, *Rut*, *ʾEster*). La table des titres lui a été montrée avant.
Closes #242.

**Ce que ça engage.** Une clé du lexique change (`berith` → `berit`), redirigée
par le site d'après la table. Les apps affichent les nouveaux titres.

## #245 · Des paragraphes de lecture

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         fusionnée (ab8c7a2)

**Pourquoi.** Décision de l'auteur : les blancs du scribe, plus des paragraphes
de sens. 41 unités, 446 lignes vides retirées, pas une lettre changée (contrôle
éprouvé sur des fautes plantées) ; la règle au §2.3. Closes #244.

**Ce que ça engage.** Le site doit rogner le `break` qui termine un verset avant
la fusion ; le pipeline devrait cesser de l'émettre.

## #247 · Le titre d'une fiche se lit, et plus aucun tréma

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur, relayé par la session iOS : *« c'est quoi cette UX
éclatée, mets plutôt "Lamekh, fils de…" »*. L'app affiche désormais la ligne
`# …` d'une fiche (#729 de l'app). Le §2.10 dit la forme du titre, et les deux
fiches renommées par #241 la reçoivent. Et le tréma quitte les
translittérations, sans exception (*« ʾEl Roʾï corrige, pas d'exception »*) :
c'était un reste d'avant la réforme, que `ʾ` et `y` remplacent. Closes #246.

**Ce que ça engage.** Aucune clé ne change. Le journal de #243 est corrigé pour
*ʿAmos*.

## #249 · Huit formes reçoivent leur puce, et le vocabulaire deviendra touchable

    ouverte le   16 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Le rapport de build liste les fiches qu'aucun lecteur n'atteint.
Huit sont des formes rangées sous un autre lemme par leur puce du §2.5 :
*gavoah*, *govah*, *gever*, *gez*, *gizzah*, *kalil*, *mamlakhah*,
*melukhah*. Elles reçoivent leur puce, comme **tov meʾod** le 12 septembre
2026. Les 52 autres sont du vocabulaire courant ; l'auteur a décidé de les
rendre touchables par le mot hébreu (« Les rendre touchables »), travail des
clients. Closes #248.

**Ce que ça engage.** Le glossaire émis passe de 163 à 171 entrées. Un lecteur
qui touche **gever** ouvre désormais sa fiche, non celle de **gavar**.

## #251 · La hiérarchie des titres des feuilles d'introduction et des fiches

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur, qui voit très mal : *« corriger la hiérarchie des titres
dans les fiches, les intros et les ḥuqqot ; mettre Régime d'auteur en ## serait
beaucoup plus cohérent »*. Les feuilles d'introduction prennent un `##` par
section, le *Régime d'auteur* fondu en une seule section (au sélecteur :
« Fondre en une section ») ; les fiches passent en `###` ce qui est une partie de
la section précédente. Règle au §2.7. Closes #250.

**Ce que ça engage.** Aucun mot ne change, hors la note de prononciation, qui
écrivait encore le het en *ch*. L'app rend `##` et `###` distincts.

## #253 · De vrais paragraphes, et un titre au corps de chaque fiche

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur, au sélecteur : « Les paragraphes », partout où un
lecteur lit. Les paragraphes qui développaient la même idée sont réunis, sans
changer un mot ; le corps des fiches qui suivait la prononciation sans titre
reçoit le sien ; la ligne du bet collée à la ligne d'avant est décollée. Règle
au §2.5 ter. Closes #252.

**Ce que ça engage.** 425 fichiers, presque tous des fiches. Les apps affichent
des paragraphes plus pleins et un titre au corps des fiches.

## #255 · Un paragraphe sans numéro après un verset en est la suite

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur ne pouvait ni sélectionner ni toucher la fin de
*Bereshit* 1:8, « Il y eut un soir… », que les paragraphes de lecture posaient
hors de tout verset. L'app la rattache au verset précédent (#766) ; la
convention s'écrit au §2.3. Closes #254.

**Ce que ça engage.** Aucun fichier du corpus ne change.

## #257 · L'état du chantier des paragraphes

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** `context/chantier-de-la-graphie.md` ne disait que #245. Il dit
maintenant tout ce qui est fait (#245, #253, #255, le privé) et ce qui reste.
Closes #256.

**Ce que ça engage.** Rien hors de ce document.

## #259 · Bereshit 7 d'un seul tenant, et la forme posée dès l'écriture

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Deux décisions de l'auteur. Au sélecteur, « Un seul tenant » :
*Bereshit* 7 repartait à ¹ au début de *Genèse* 8, et l'app confondait les deux
versets ⁵ ; il va de ¹ à ⁴⁶, et la clause du §2.2 est retirée. Et *« je veux plus
jamais avoir à faire ce genre de passe post-écriture »* : les paragraphes et la
hiérarchie des titres se posent dès la rédaction (§2.3, §9). Closes #258.

**Ce que ça engage.** Les versets 1 à 22 de la seconde moitié de *Bereshit* 7
deviennent 25 à 46 : un surlignage posé sur l'un d'eux pointe désormais un autre
verset.

## #261 · Dire au journal qui a été prévenu pour *Bereshit* 7

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** La manageuse l'a demandé : l'entrée de #259 ne disait pas que
Pinkha et iOS avaient été prévenus, ni ce qu'ils en avaient conclu. Sans cela,
la prochaine session à la lire poserait la même question. Closes #260.

**Ce que ça engage.** Une ligne du journal, à reporter chez l'app et le site.


## #263 · Quatre intraduisibles de plus, et le balisage posé dès l'écriture

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur fait de **sar**, **shed**, **tsiyyi** et **saʿir** des
intraduisibles, avec leurs pluriels. Au sélecteur pour les deux premiers,
par message pour les deux autres. Et la règle « la forme dès l'écriture »
(§2.3) gagne le balisage : noms, intraduisibles, renvois en toutes lettres,
mots hébreux en italique qui ont leur fiche. Closes #262.

**Ce que ça engage.** Quatre entrées de plus au glossaire. Les fiches suivent
dans le chantier des fiches de vocabulaire.

## #265 · Le grec translittéré : η en ē, ω en ō, χ en kh

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Les Lettres écrivaient *chronos* et *khoikos* à quelques lignes
d'écart, et rien ne fixait χ ni ω. L'auteur a tranché au sélecteur : χ en
`kh`, et la barre pour les deux voyelles longues, ē et ō. Closes #264.

**Ce que ça engage.** La table du §2.1, et 40 translittérations converties
dans le public. Deux formes hébraïques d'avant la réforme corrigées au passage
dans les exemples du §2.1 (*Ruaḥ ha-Qodesh*, *ḥokhmah*), et le numéro de
Strong de Ḥoul : 2343, le fils d'ʾAram, et non 2342 a, le verbe.

## #267 · Une ligne par livre pour les épîtres doubles et triples

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Le pipeline ne reconnaissait aucun renvoi vers 1-2 Corinthiens,
1-2 Thessaloniciens, 1-2 Timothée, 1-2 Pierre et 1-3 Jean : la table du §2.6
les groupait sur cinq lignes, et il refuse de déduire un rang. Relevé par la
session iOS. Closes #266.

**Ce que ça engage.** Onze lignes, avec les noms de `corpus-order.md`.

## #269 · Les fiches de sar, shed, tsiyyi et saʿir

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Le site ne se déployait plus : les quatre intraduisibles de #263
n'avaient pas de fiche, donc pas de définition. Closes #268.

**Ce que ça engage.** Quatre fiches, relevées sur le témoin. Elles restent à
relire par l'auteur.

## #271 · Des faits du témoin corrigés dans le corpus

    ouverte le   17 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Trois niveaux 3 ne suivaient pas le témoin, le §1 citait un verset
araméen pour *ḥazon*, et des graphies d'avant la réforme restaient. Un fait
trouvé faux dans `locked/` se corrige : l'arbitrage reste à l'auteur, pas la
correction d'un fait. Closes #270.

## #273 · La translittération du 21 décembre : la règle et le générateur

    ouverte le   21 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** Décisions de l'auteur du 21 décembre. Closes #272.

**Ce que ça engage.** Une section du §2.9 et `scripts/translitterer.py`. Aucun
texte du corpus ne change encore.

## #275 · Le nom de l'auteur dans sa nouvelle graphie

    ouverte le   21 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur écrit son nom *Shāʾèlyèʾl* et en fixe le sens. Au
sélecteur, il garde ce nom dans le vault public. Closes #274.

**Ce que ça engage.** Le §1, `context/auteur.md`, une ligne du tableau commun, et
la place de l'alef muet au §2.9 (*Dāniyyéʾl*).

## #277 · Le nom de l'auteur : la vocalisation définitive

    ouverte le   21 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur corrige la vocalisation de son nom : שָׁאֵלְיֵאל,
*Shāʾélyéʾl*. #275 portait deux segol. Closes #276.

**Ce que ça engage.** Le §1, `context/auteur.md`, la ligne du tableau commun, et
une précision au §2.9 sur le shva muet après une voyelle longue.

## #279 · Yāhūah, une hypothèse dans la fiche YHWH

    ouverte le   21 décembre 2026, par le vault
    vers         lambda-corpus
    état         ouverte

**Pourquoi.** L'auteur retient *Yāhūah* (יָהוּהַּ) comme hypothèse de
prononciation du Nom, et décide au sélecteur qu'elle ne paraît que dans la fiche.
Closes #278.

**Ce que ça engage.** La fiche **YHWH** et la puce du §2.5. Le texte ne change pas.
