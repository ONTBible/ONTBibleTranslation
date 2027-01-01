# ONT — ONTOLOGIE NOUVELLE TRADUCTION
## DOCUMENT DE RÉFÉRENCE COMPLET POUR LA TRADUCTION AUTONOME

@knowledge/ASSISTANTS.md

> ## À faire à la fin de **chaque** travail, sans exception
>
> Ce dépôt est l'un de ceux d'un même projet, rangés côte à côte sous
> `~/ONTBible/` — avec `ONTBibleApp` (le pipeline, la liseuse iOS, le backend)
> et `ONTBibleWebapp` (`ontbible.com`). La racine porte son propre
> `CLAUDE.md`, qui se charge aussi ici : **ouvrir les sessions depuis
> `~/ONTBible/`**, les voisins sont alors visibles.
>
> Avant de dire qu'un travail est fini, **lire [`SYNCHRONISATION.md`](SYNCHRONISATION.md)
> et appliquer sa règle** : demander ce que ce travail change pour les deux
> autres dépôts, le porter chez eux dans la même session, et inscrire la ligne
> au journal.
>
> Ce dépôt est **la source de tout le reste**. Le pipeline de `ONTBibleApp` lit
> le vault et en écrit `dist/`, que la liseuse embarque et que le site compile.
> Renommer un livre, changer une structure de fichier ou une convention de
> balisage se répercute donc jusqu'à l'App Store — et rien ici ne le signale.

> ## Deux crochets git tournent ici, et la garde n'est pas eux
>
> `scripts/crochets/` porte deux crochets, versionnés pour être relus et
> corrigés comme le reste. **Git ne les installe jamais tout seul** — un dépôt
> cloné ne doit pas pouvoir exécuter du code à l'insu de qui le clone, et
> `.git/hooks` n'est donc pas versionnable. La pose est une commande :
>
>     python3 scripts/crochets/poser.py --dire    l'état, sans rien écrire
>     python3 scripts/crochets/poser.py           pose ce qui manque
>
> | crochet | ce qu'il refuse |
> |---|---|
> | `commit-msg` | un trailer Claude dans le message — consigne de l'auteur du 7 septembre 2026 |
> | `pre-commit` | un commit qui périmerait `DECISIONS.md` |
>
> **La garde est la CI, pas eux.** Elle tourne sur chaque pull request, chez
> tout le monde, et c'est elle qui décide. Ces crochets ne font qu'annoncer à la
> seconde ce qu'elle dirait vingt minutes après la poussée. **Un crochet absent
> ne crée donc aucun trou** — il coûte un aller-retour de PR rouge, pas de la
> sûreté. Le jour où quelque chose reposerait sur l'un d'eux, ce serait un défaut
> de conception.
>
> **Une pose couvre toutes les sessions**, les worktrees partageant le même
> dossier git. C'est commode, et ça demande d'être dit : poser un crochet change
> le comportement du commit de six voisins qui ne l'ont pas installé.
>
> **Et `DECISIONS.md` se réengendre, il ne se recopie pas.** Il compte aussi les
> fichiers du vault et les fiches — donc **ajouter une fiche suffit à le
> périmer**, sans qu'aucune ligne datée soit en cause. Trois pull requests de
> deux sessions ont rougi là-dessus le 18 septembre 2026, et le premier
> diagnostic — « une ligne datée » — était trop étroit : il couvrait les trois
> cas par coïncidence et laissait dehors le plus fréquent.

---

## 1. QU'EST-CE QUE L'ONT ?

L'ONT est une traduction et reconstruction françaises du **corpus hébreu et araméen antique** fondées sur **l'ontologie hébraïque antique fonctionnelle**. Elle a été fondée et est dirigée par son auteur — **Shāʾélyéʾl** (שָׁאֵלְיֵאל : celui qui ne refuse rien à Dieu) — en collaboration avec Claude comme co-traducteur. Voir `context/auteur.md`.

**Le principe fondamental :** Dans le monde hébreu antique, une chose n'existe pas parce qu'elle a une substance matérielle, mais parce qu'elle a une **fonction assignée, un nom, un rôle dans un système ordonné**. Créer ne signifie pas fabriquer de la matière — cela signifie ordonner, nommer, attribuer un rôle, inaugurer un espace fonctionnel. Le cosmos hébreu n'est pas une usine, c'est un Temple.

**Architecture du corpus — la Kenesset (כְּנֶסֶת) :**

Le corpus hébreu et araméen de l'ONT est nommé **Kenesset** (כְּנֶסֶת) — "le rassemblement, l'assemblée." Acronyme des quatre modes : **כ** (Ketouvim) + **נ** (Neviʾim) + **ס** (Nistarot — racine *satar* סָתַר) + **ת** (Torah) = כְּנֶסֶת. Remplace "Tanakh" comme nom du corpus dans l'ONT : Tanakh désignait les trois modes canoniques (Torah/Neviʾim/Ketouvim) ; Kenesset désigne les quatre modes fonctionnels incluant les Nistarot. Distinct de la *Berit Hadashah* qui est son propre corpus.

Le corpus est structuré en quatre catégories fonctionnelles. Ce ne sont pas des divisions canoniques — ce sont des modes distincts d'engagement avec le réel. Le critère est ontologique : si la distinction fonctionnelle est réelle, elle mérite un nom (*qara*).

| Catégorie | Mode ontologique | Fonction |
|---|---|---|
| **Torah** | *Institution* | La Torah constitue le réel — *bara*, *qara*, *natan*. Le cosmos passe du *tohu wavohu* à l'ordre fonctionnel. La Torah est l'acte par lequel le réel devient réel. |
| **Neviʾim** | *Lecture dans l'histoire* | Le navi lit l'alliance dans le temps visible et prononce le *mishpat* — discernement de l'alignement ou désalignement covenantal. Problème toujours national : Yisraʾel ↔ alliance ↔ terre ↔ roi ↔ Temple. |
| **Ketouvim** | *Habitation intérieure* | Là où le cosmos constitué (Torah) et lu (Neviʾim) rencontre l'être humain dans son expérience concrète. Job souffre, les Tehilim crient, Qohelet interroge, Ruth agit. Mode d'intériorité et de réponse vécue. |
| **Nistarot** | *Traversée architecturale* | De *satar* (סָתַר) : structurellement voilé. *Deutéronome* 29:28 : *hanistarot laYHWH Eloheinu* — les choses cachées appartiennent à YHWH. Les Nistarot révèlent les structures invisibles derrière l'histoire : hiérarchies célestes, conseil divin, temps comme structure cosmique, puissances derrière les empires. Mode vertical — l'architecture du réel que le regard ordinaire ne traverse pas. |

**Textes-charnières Neviʾim / Nistarot :** Yehezqel (merkavah ch. 1, Temple cosmique ch. 40-48), Zekharyah 1-8 (visions nocturnes avec médiateur angélique), Yeshayahu 24-27 (jugement cosmique), Daniel 7-12 (visions architecturales, *qetz*). Ces textes restent dans les Neviʾim — ils sont des portes, pas des résidents des Nistarot.

**Nistarot — jamais "Giluyim"** : *Giluy* / *galah* (גָּלָה) est un calque rabbinique tardif du grec *apokalupsis* — rejeté. Le terme natif est *nistarot* (Deutéronome 29:28), utilisé par la communauté de Qumrân elle-même pour désigner les réalités voilées révélées aux *maskilim*.

**Périmètre du corpus :** L'ONT ne se limite pas à la Bible canonique — le "canon" est une construction tardive (IVe siècle et après) qui n'existait pas à l'époque de la rédaction des textes. Le projet travaille sur l'ensemble de la bibliothèque d'un Juif lettré du Second Temple : textes canoniques ET pseudépigraphiques. **Critère d'inclusion :** tout texte en hébreu ou araméen antique qui illumine le cosmos hébreu depuis l'intérieur. **Critère d'exclusion :** tout texte qui a absorbé des catégories hellénistiques (grecques), même s'il est d'auteur juif — Philon d'Alexandrie, *Sagesse de Salomon*, 4 Maccabées. Le filtre n'est pas canonique, il est ontologique : est-ce que le texte pense en hébreu ou en grec ? La distinction canon/apocryphe n'existe pas dans l'ONT.

**Répartition du corpus étendu dans les quatre catégories :**

*Ketouvim* (mode d'habitation intérieure) : *Tehilim*, *Mishlei*, *Iyov*, *Shir Hashirim*, *Ruth*, *Qohelet*, *Esther*, *Ezra-Nehemyah*, *Divrei Hayamim*, *Toledot Adam ve-Ḥawwah* (Vie d'Adam et Ève — mode narratif/expérientiel dominant ; cas limite à réévaluer), *Sefar Gibbaraya* (Livre des Géants — les *gibbaraya* pris dans le drame cosmique cherchant à interpréter leurs rêves ; même structure que Iyov : mode expérientiel, pas architectural).

*Torah* (mode d'institution) — corpus étendu : *Yovelim* (Jubilés) — retelling normatif et législatif de Bereshit-Shemot ; les tablettes célestes et le médiateur angélique sont des dispositifs d'autorité Torah-niveau, non un contenu de traversée architecturale. Yovelim institue et ordonne — il emprunte l'épistémologie Nistarot sans en être.

*Nistarot* (mode de traversée architecturale) : *Daniel*, *Ḥanokh*, *Ḥazon Avraham* (Apocalypse d'Abraham), *Ḥazon Ezra* (2 Ezra — ch. 3-14 uniquement ; ch. 1-2 et 15-16 sont des additions chrétiennes hellénisées exclues), *Ḥazon Barukh* (Apocalypse de Baruch — syriaque, original hébreu probable), *Tsavaʾat Lévi* (Testament de Lévi araméen de Qumrân — pas les Testaments des 12 Patriarches dans leur ensemble, trop christianisés).

**Terminologie ONT pour les textes de vision :** *ḥazon* (חָזוֹן — vision prophétique reçue, terme natif du Second Temple : Daniel 8:1 ; titres de Yeshayahu, Ovadyah, Nahum, Havaquq) pour tous les textes de vision SAUF le *Maḥazeh Yohanan* qui garde *maḥazeh* (מַחֲזֵה) — décision délibérée pour créer l'écho avec *Genèse* 15:1 (*bamaḥazeh*) : la vision inaugurale de la *berit* et la vision finale du cosmos racheté dans la même modalité. Ne pas utiliser *giluy* (hébreu rabbinique tardif, calque du grec *apokalupsis*) — le terme natif est *ḥazon*.

**Extension *Berit Hadashah* :** L'ONT inclut également la *Berit Hadashah* (בְּרִית חֲדָשָׁה) — titre tiré de *Jérémie* 31:31, non pas le "Nouveau Testament" de la tradition latine tardive. Le même critère ontologique s'applique : lus à travers le prisme de l'ontologie hébraïque antique fonctionnelle, ces textes font apparaître la même structure cosmique hébraïque — *davar* performatif, *berit*, *tsedaqah*, *ruaḥ*, *kavod*.

**Structure fonctionnelle de la *Berit Hadashah* — quatre modes parallèles à la Kenesset :**

| Mode | Corpus *Berit Hadashah* | Fonction parallèle |
|---|---|---|
| **Besorot** (la Fondation — Évangiles) | **Besorot** (בְּשׂוֹרוֹת) — *besorah* : annonce royale d'un acte accompli. Subdivisées en *Eduyot* (*Marqus*, *Matityahu*, *Luqas* — trois témoins au sens de *Deutéronome* 19:15) et *Bereshit ha-Yohanan* (séparée — *besorah* cosmique-inaugurale, écho de *Bereshit* 1) | Institue qui est Yeshuaʿ — fondation cosmique, *davar* inaugurale |
| **Neviʾim** | **Igerot** (אִגְּרוֹת) — lettres adressées, *devarim* fonctionnels | Confrontation covenantale depuis la position du *mishpat* — lecture de l'alignement/désalignement des communautés dans la *berit* |
| **Ketouvim** | **Gevurot ha-Neviʾim** (גְּבוּרוֹת הַנְּבִיאִים) — les *gevurot* de **YHWH** accomplies *à travers* ses *neviʾim* | Chronique narrative des actes de puissance de **YHWH** dans l'histoire — mode expérientiel et testimonial |
| **Nistarot** | **Maḥazeh Yohanan** (מַחֲזֵה יוֹחָנָן) — même terme qu'en *Genèse* 15:1, dans la lignée de Yehezqel, Daniel et Ḥanokh | Traversée architecturale — les structures invisibles derrière l'histoire, le cosmos racheté |

**Note terminologique — *navi* / *shaliaḥ* : une seule réalité fonctionnelle.** Tout *navi* authentique est structurellement un *shaliaḥ* et tout *shaliaḥ* accomplit la fonction du *navi* — ils ne sont pas deux catégories analytiquement distinctes. La décomposition *navi* / *shaliaḥ* / *evangeliste* / *pasteur* / *enseignant* (Éphésiens 4:11) est une décompression grecque d'une réalité hébraïque unifiée. Ne jamais traiter ces termes comme des fonctions mutuellement exclusives dans l'ONT.

**Pourquoi *Gevurot ha-Neviʾim* et non *Maʿasim HaShlichim*.** *Gevurot* (de *gavar* גָּבַר — être puissant, l'emporter) : les actes de puissance de **YHWH** — **YHWH** est le sujet grammatical, les *neviʾim* sont l'instrument. *Maʿasim* (de *asah* — faire) avec *ha-shliḥim* (les envoyés) : les actes des *shliḥim* — les humains comme sujets grammaticaux. La première formulation est hébraïque-fonctionnelle (*gevurot* appartient au vocabulaire de la puissance divine dans les *Tehilim* et les *Neviʾim*) ; la seconde importe la catégorie grecque de l'*apostolos* comme agent autonome.

**Référence académique principale :** John H. Walton — *The Lost World of Genesis One*. L'approche fonctionnelle-ontologique de l'hébreu biblique. Le paradigme du Temple cosmique proche-oriental.

---

## 2. CONVENTIONS TYPOGRAPHIQUES FIXES

Ces conventions sont **immuables** et s'appliquent à tout l'ONT sans exception.

### 2.1 Les trois niveaux du texte

**Niveau 1 — Corps de la traduction** : texte normal. Ce que l'hébreu dit directement.

**Niveau 2 — Gloses** : *[entre crochets en italique]*. Ce que le champ sémantique du mot hébreu porte implicitement pour le lecteur hébreu, rendu explicite pour le lecteur français. Ces gloses sont **indispensables** — elles explicitent l'implicite hébreu, elles n'inventent pas.

**Niveau 3 — Termes hébreux** : (translittération / הָעִבְרִית). Toujours les deux — la translittération ET l'hébreu, séparés par une barre oblique.

**Une seconde langue au niveau 3 : le grec — décision de l'auteur du 15 décembre 2026.**
==Dans la *Berit Hadashah* et dans tout corpus qui la suit, le niveau 3 porte
l'hébreu ET le grec== : après une barre verticale, ==le mot grec== que le texte
emploie ou qu'il appelle. C'est la norme, et non une option — une annotation qui
n'aurait que l'hébreu y est une annotation à compléter :

    (*qahal* / קָהָל | *ekklēsia* / ἐκκλησία)
    (*Ruaḥ ha-Qodesh* / רוּחַ הַקֹּדֶשׁ | *to Hagion Pneuma* / τὸ ἅγιον πνεῦμα)

==L'hébreu vient d'abord, et il reste obligatoire== : le grec ne remplace jamais
la paire hébraïque, il s'y ajoute. C'est la règle du projet rendue visible — la
*Berit Hadashah* se lit depuis l'hébreu qu'elle porte, et le grec montre par quel
mot ce sens a voyagé. Chaque paire garde sa forme : la translittération en
italique, une barre oblique, l'écriture d'origine.

La forme a été inaugurée dans un texte de l'atelier, et elle vaut ==dès la
*Berit Hadashah*==. ==Le pipeline ne la lit pas encore== : tant qu'il ne la lit
pas, tout ce qui suit la première barre oblique tombe dans la case de l'hébreu.
Un texte qui l'emploie attend donc ce support avant de paraître.

**Comment s'écrit le grec translittéré.** Premiers emplois et décisions de
l'auteur des 15 et 17 décembre 2026 :

| lettre | rendu | exemples |
|---|---|---|
| η *ēta* | `ē` | *ekklēsia* |
| ω *ōmega* | `ō` | *atenizō*, *arkhōn* |
| υ *upsilon* | `u` | *dunamis*, *kurios* |
| φ *phi* | `f` | *sofia*, *fobos* |
| χ *khi* | `kh` | *khronos*, *arkhē* |
| θ *thēta* | `th` | *theos* |
| κ *kappa* | `k` | *ekklēsia*, *kardia* |
| esprit rude | `h` | *Hagion* |

==Les deux voyelles longues portent la même barre== : η s'écrit `ē` et ω
s'écrit `ō`. Décision de l'auteur du 17 décembre 2026, au sélecteur : *« ō et ē,
la barre partout »*. η s'était écrit `ê` deux jours plus tôt ; prendre `ō` en
gardant `ê` aurait mis deux signes sur la même idée, et la barre est la
convention savante. ==χ s'écrit `kh`==, décision du même jour, comme le khaf
hébreu : `ch` n'est plus employé nulle part depuis que le het s'écrit `ḥ`, et un
francophone le lit comme dans « chat ». Relevé en préparant les fiches des mots
grecs des Lettres, qui écrivaient *chronos* et *khoikos* à quelques lignes
d'écart.

==Le φ se rend `f`, jamais `ph`== : c'est la règle du pe spirant au §2.9,
appliquée au grec pour la même raison — `ph` paierait un digramme sans rien
distinguer, aucune autre lettre grecque ne donnant `f`. Et υ se rend `u`, qui
est, pour un lecteur francophone, ==le son même de la lettre==. Le reste de
l'alphabet se fixera au premier emploi, sur le même principe.

Le mot grec se choisit ==sur la mesure, non de mémoire== : le pont Septante
dit comment la Septante rend chaque mot hébreu — *lev* donne καρδία à 93 %,
*ḥokhmah* σοφία à 94 %, *yirʾah* φόβος à 89 %.

### 2.2 Numérotation des versets

Exposants : ¹ ² ³ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹ ¹⁰ ¹¹ ¹² ¹³ ¹⁴ ¹⁵ ¹⁶ ¹⁷ ¹⁸ ¹⁹ ²⁰ ²¹ ²² ²³ ²⁴ ²⁵ ²⁶ ²⁷ ²⁸ ²⁹ ³⁰ ³¹ ³² ³³ ³⁴

**Règle absolue — numérotation interne :** Chaque **parashah** (Bereshit N, Shemot N, etc.) repart toujours de ¹, quel que soit le numéro de verset biblique auquel elle commence. Si une **parashah** couvre Genèse 9:18-29, ses versets sont numérotés ¹ à ¹² — jamais ¹⁸ à ²⁹. Et elle se numérote **d'un seul tenant**, même quand elle couvre deux chapitres bibliques. Les numéros de versets bibliques ne sont jamais transposés dans l'ONT — ils figurent uniquement dans le sous-titre de référence *(Genèse / בְּרֵאשִׁית X:X-X)*.

**D'un seul tenant — décision de l'auteur du 17 décembre 2026**, au sélecteur :
« Un seul tenant ». La règle disait qu'un chapitre biblique commencé au milieu
d'une **parashah** repartait à ¹. *Bereshit* 7, qui couvre *Genèse* 7 et 8, allait
donc de ¹ à ²⁴ puis de ¹ à ²² : deux versets ⁵ dans une même unité, que l'app ne
pouvait distinguer — ni à la sélection, ni au partage, ni au surlignage — et un
renvoi « *Bereshit* 7:5 » qui ne désignait plus un verset (§2.6). *Bereshit* 1, lui,
ne repartait pas à ¹ pour *Genèse* 2:1-3. *Bereshit* 7 va désormais de ¹ à ⁴⁶ ; le
sous-titre garde le renvoi biblique.

### 2.3 Structure des chapitres

Les chapitres de l'ONT sont des **unités fonctionnelles** — un bloc se clôt quand une fonction cosmique est accomplie, pas quand un numéro de chapitre biblique change. Les numérotations de chapitres bibliques (introduites par le cardinal Stephen Langton au XIIIe siècle) sont des divisions administratives médiévales — souvent arbitraires. L'ONT les ignore au profit de la cohérence fonctionnelle.

**Exemple appliqué :** *Genèse* 2:1-3 appartient fonctionnellement à la Fondation 1 (*Bereshit* 1) — c'est le couronnement du récit d'orchestration cosmique, pas le début d'un nouveau récit.

**Le mot « chapitre » devient faux, et c'est pourquoi les liseuses offrent les deux registres.** Décision de l'auteur du 25 août 2026 : *quand une **parashah** ne recouvre pas les mêmes chapitres que les traductions habituelles, c'est « **parashah** » le mot juste.* Nommer « Chapitre 7 » une unité qui couvre *Bereshit* 7 et 8 n'est pas une approximation de confort — c'est un intitulé qui ment sur ce que le lecteur a sous les yeux, et qui l'enverra chercher dans sa Bible un découpage que l'ONT n'a pas.

Le réglage *Chapitre* / *Parashah* de l'app et du site n'est donc pas une préférence de registre. C'est une **béquille** : « Chapitre » permet d'avancer avant de savoir, et cesse d'être exact dès que l'unité s'écarte du découpage reçu. La fiche `lexique/parashah.md` porte l'explication que le lecteur reçoit ; la présente règle porte celle qui engage le traducteur.

**Les paragraphes de lecture — décision de l'auteur du 16 décembre 2026.** La
liseuse fondait tous les versets d'une section en un seul bloc, et la lecture
était *« un peu indigeste »*. Au sélecteur : ==les blancs du scribe, plus des
paragraphes de sens==.

- **Un livre qui a un témoin hébreu** coupe toujours là où le scribe a laissé
  un blanc, *petuḥah* ou *setumah* (relevés dans
  `sources/he-wlc/scribal-breaks.json`) — c'est la raison même qui fait d'une
  unité une **parashah**. À l'intérieur d'un bloc trop long, on coupe au sens :
  là où la scène, le locuteur, le temps ou le lieu change.
- **Un livre sans témoin hébreu** n'a que des paragraphes de sens.
- **La marque** est un paragraphe Markdown : les versets d'un même paragraphe se
  suivent sans ligne vide, et une ligne vide sépare deux paragraphes.
- **Un paragraphe sans numéro qui suit directement un verset en est la
  suite** : il appartient à ce verset, qu'on sélectionne et touche avec lui
  (app #766). C'est le cas de « Il y eut un soir… » après le verset ⁸ de
  *Bereshit* 1, que la lecture laissait hors de tout verset. Un titre entre
  les deux rompt le lien. ==Un vrai commentaire entre deux versets se pose
  donc sous un titre== — ou il demande une marque, à inventer avec l'app.

**Les paragraphes s'écrivent dès la rédaction — décision de l'auteur du
17 décembre 2026** : *« tous les textes doivent prendre en compte les paragraphes
maintenant, je veux plus jamais avoir à faire ce genre de passe post-écriture »*.
Tout texte qu'un lecteur lit — unité, fiche, ḥuqqah, feuille d'introduction —
naît en paragraphes de sens (ci-dessus pour les versets, §2.5 ter pour la
prose), avec sa hiérarchie de titres (§2.7, §2.5 ter) et sans pont français entre
parenthèses. Le balisage aussi se pose en écrivant : un nom qui a sa fiche
entre `[[…]]`, un intraduisible en `**…**`, un renvoi biblique avec le nom du
livre en entier (« 1 Rois 19:19 », jamais « 1 R »), et un mot hébreu en
italique qui a sa fiche — l'app le rend touchable quand une fiche le déclare,
comme lemme ou dans ses Formes. Une consigne donnée à un agent qui écrit le
rappelle. ==Une passe de mise en forme après coup est le signe que la règle a
été oubliée à l'écriture.==

L'auteur n'a pas voulu valider les coupures une à une (*« je verrai dans
l'app »*). La première passe, le même soir, a retiré 446 lignes vides dans 41
unités, sans changer une lettre : *Bereshit* passe de 483 blocs de versets à
151, en respectant ses 51 blancs du scribe.

### 2.4 Formules fixes

**Formule d'accomplissement :** "Et il advint, et demeura conformément à ce qui avait été formulé" (*wayehi khen* / וַיְהִי-כֵן)

**Formule d'évaluation divine :** "Et Elohim examina et constata que c'était **tov**" (*vayar / ki tov* / וַיַּרְא כִּי-טוֹב)

**Formule du soir et du matin :** "Il y eut un soir (*ʿerev* / עֶרֶב), puis un matin (*boqer* / בֹּקֶר) — ce fut le [N]e jour (*yom* / יוֹם)"

**Exception Jour Un :** "ce fut le Jour Un (*yom ʾeḥad* / יוֹם אֶחָד)" — avec majuscules, car *eḥad* est le cardinal "un" pas l'ordinal "premier".

### 2.5 Marquage des termes intraduisibles — convention Affinity Publisher

**Règle absolue :** Tout terme intraduisible doit être entouré de `**...**` dans les fichiers .md. Ces marqueurs permettent à Affinity Publisher de détecter automatiquement ces termes et d'appliquer le style typographique "Transliteration" lors du copier-coller.

**Cette règle s'applique partout** : corps de la traduction (niveau 1), gloses (niveau 2), et notes de bas de section. Elle ne s'applique PAS à l'intérieur des translittérations de niveau 3 `(*terme* / הֵבְרִי)` — le terme y est déjà balisé.

**Liste complète des termes à baliser :**
- `**ʾElohim**` / `**ʾelohim**`
- `**YHWH**` — quatre lettres, et rien d'autre dans le texte. ==La prononciation
  *Yāhūah* (יָהוּהַּ) est une hypothèse de l'ONT, et elle ne paraît que dans la
  fiche `lexique/YHWH.md`==, avec les objections et les autres reconstructions.
  Décision de l'auteur du 21 décembre 2026. Ni les versets ni les **shemot**
  théophores ne changent.
- `**Ruaḥ**` / `**ruaḥ**` — ==l'article suit l'accord que porte le verset==,
  décision de l'auteur du 23 décembre 2026. L'hébreu accorde ce mot le plus
  souvent au féminin, parfois au masculin : on lit le verbe ou l'adjectif du
  verset, et l'on écrit « la » ou « le » d'après lui. *Genèse* 1:2 porte
  *məřaḥèfèth*, un féminin : « la **Ruaḥ** ». Là où aucun verset n'est en
  cause, ou quand il ne montre pas l'accord, on écrit « la », le genre
  ordinaire du mot.
- `**Nefesh**` / `**nefesh**` — ==au féminin==, comme en hébreu : « la
  **nèfèsh** », « une **nèfèsh** vivante ». Décision de l'auteur du 23 décembre
  2026.
- `**Neshamah**` / `**neshamah**`
- `**ʾishshah**` / `**ʾIshshah**` et formes dérivées : `**ʾishto**`, `**ʾeshet**` — au pluriel, qui a sa fiche : *nashim*, construit *neshei*
- `**ʾish**` / `**ʾIsh**` — au pluriel, qui a sa fiche : *ʾanashim*, construit *ʾanshei* — **RÈGLE DE DÉDUCTION : toute forme dérivée d'un terme intraduisible est elle-même intraduisible. Ne jamais rendre *anashim* par "hommes".**
- `**Shem**` (pluriel *Shemot*, qui a sa fiche) quand c'est le concept — ==en minuscule, `**shem**`, sauf le **Shem** de **YHWH**==, décision de l'auteur du 16 décembre 2026 (voir « La majuscule d'un intraduisible », après cette liste). La règle précédente faisait dépendre la majuscule du déterminant qui précédait — *le, son, leur…* — et rien de ce qu'elle distinguait n'était dans le mot
- `**kavod**` / `**Kavod**`
- `**Tahor**` / `**tahor**` / `**loʾ tahor**`
- `**ʿOlah**` / `**ʿolah**` (pluriel *ʿOlot*, *ʿolot*, qui a sa fiche)
- ==La périphrase « l'Être façonné du sol » est retirée le 28 septembre 2026==, sur décision de l'auteur. Elle rendait le générique *ha-adam* dans *Bereshit* 1-7 et dans tout récit antédiluvien, ==pour faire voir l'étymologie== *ʾadamah* → *ʾadam* que le français ne peut pas faire entendre.
  ==Elle a été retirée parce qu'elle faisait l'inverse de ce qu'elle promettait.== Deux motifs, et le second est le plus fort :
  ==elle ferme ce que l'hébreu laisse ouvert==. « L'Être façonné du sol » affirme *ceci est l'espèce, pas quelqu'un* — c'est la troisième fermeture du §4.11, après la majuscule et la minuscule, et ==la plus visible des trois==. Or la tension entre le personnage et l'espèce est ==ce que le texte porte==, et le §4.11 commande de la restituer ;
  ==et elle empêchait de voir la parenté qu'elle expliquait==. Elle a été forgée quand *ʾadamah* était encore traduit. Depuis le 12 septembre 2026 il est intraduisible : `**ʾAdam**` et `**ʾadamah**` sont donc ==deux mots d'or côte à côte, qui partagent leurs lettres==. La périphrase était une béquille d'avant cette déclaration, et elle occupait la place où la parenté se serait vue.
  ==62 occurrences converties== dans 18 fichiers, dont 15 verrouillés, et `lexique/letre-faconne-du-sol.md` supprimée — une fiche ne sert qu'un mot que le lecteur touche, et plus personne ne touchera celui-là. ==Le critère de l'ère disparaît avec elle== : `**ʾAdam**` vaut partout, et ==seul l'article de l'hébreu départage ses trois formes==.
- `**ʾAdam**` / `l'**ʾAdam**` / `**ha-ʾAdam**` (Bereshit 8 et suivants) —
  intraduisible. ==Le personnage et l'espèce sont un seul mot==, décision de
  l'auteur du 12 septembre 2026 : l'hébreu n'a pas de majuscule, et ce n'est pas
  une lacune de graphie. Celui du Jardin s'appelle ainsi ==parce qu'il est==
  l'*ʾadam* tiré de l'*ʾadamah* — le nom y est la désignation de la nature, non
  une étiquette posée dessus. Le corpus dit d'ailleurs *benei ha-ʾadam* en visant
  littéralement celui-là, et c'est ce qui rend lisible son vis-à-vis, *benei
  ha-ʾElohim* (*Genèse* 6:2) : ==deux lignées nommées par ce dont elles sortent==.

  ==Trois formes, un seul lemme== — et c'est ==l'article qui les départage, non
  la casse== :

      **ʾAdam**        nu, sujet ou nom          « **ʾAdam** formula devant eux »
      l'**ʾAdam**      article français          « le verbe de l'**ʾAdam** dans le Jardin »
      **ha-ʾAdam**     article hébreu porté      « le sang de **ha-ʾAdam** »

  ==La troisième forme est la raison d'être des deux autres.== Le §4.11 pose que
  le français n'a aucune forme neutre : capitale ou non, il affirme. Ici on
  échappe au piège, parce que ==l'hébreu porte lui-même la marque== — l'article,
  qu'il emploie précisément pour dire l'espèce. On ne tranche donc plus, on
  ==translittère ce que le verset écrit==.

  On emploie `**ha-ʾAdam**` là où le verset porte l'article ==et où l'ONT rend
  le verset== : le corps d'une **parashah**, ou une glose qui ==cite== un verset
  au lieu d'en parler. L'article français ==s'efface alors==, comme pour
  `**ha-satan**` — *« Et **ha-satan** se retira »*, jamais *« le ha-satan »*. Une
  glose qui commente garde `l'**ʾAdam**` : son article est de la prose française,
  pas un rendu de l'hébreu. La règle est celle du §2.9 sur les ethnonymes, et
  elle évite ==l'article doublé==.

  ==Passe du 12 septembre 2026== : 45 en forme nue, 29 avec l'article français,
  15 avec le `ha-`. Le personnage de *Toledot Adam ve-Ḥawwah* s'écrivait jusque-là
  ==nu et sans balise== — le lecteur ne pouvait pas le toucher.
- `**mabbul**` — terme technique du déluge de Noaḥ, utilisé sans traduction française dans le corps du texte à partir de Bereshit 8
- `**naḥam**`. Premier emploi *Genèse* 5:29.
- `**ʾAdonai**` — s'écrit seul ou combiné : `**ʾAdonai** **YHWH**`. Premier emploi *Genèse* 15:2.
- `**ʾEl**` — intraduisible depuis le 31 août 2026 : le nom du dieu au sommet de l'ordre (אֵל), au singulier. **Se balise aussi dans les gloses qui expliquent un Shem théophore** — « **ʾEl** entend » pour Yishmaʿel, « qui est comme **ʾEl** ? » pour Mikhaʾel, « **ʾEl** guérit » pour Rafaʾel : c'est le même **ʾEl**, et le lecteur doit pouvoir le toucher là où il le rencontre. ==Ne pas baliser== la particule à l'intérieur d'une translittération de niveau 3 — `(*ʾel* / אֵל)` la porte déjà —, ni les composés qui ont leur propre entrée : `**ʾEl ʿElyon**`, `**ʾEl Roʾi**`, `**ʾEl Shaddai**`.
- `**YHWH ʾElohim**` — deux mots, les deux en gras. La formule de *Bereshit* 2-3,
  où elle paraît vingt fois de suite puis presque plus jamais dans la Torah : celui
  qui a ordonné le cosmos est celui qui parle à cet homme-là. ==Ne pas anticiper le
  traitement de **YHWH**==, que le §7 réserve à *Exode* 3:1-15.
- `**ʾAdonai YHWH**` — deux mots, les deux en gras, et ==un lemme à part== comme
  `**YHWH ʾElohim**`. Décision de l'auteur du 16 septembre 2026. Le témoin y écrit
  le Nom ==avec d'autres voyelles que partout ailleurs== — יְהוִה et non יְהוָה —, et
  les lexiques lui donnent pour cela ==un numéro distinct==, 3069. Ce n'est pas un
  second Nom : c'est ==une seconde consigne de lecture==, pour le cas où la
  première se répéterait. Mesuré sur le témoin : ==306 emplois sur 306== ont
  **ʾAdonai** adjacent, devant ou derrière, sans une exception. Le niveau 3 du
  corps la rend touchable ==sans qu'aucun verset change==. Premier emploi
  *Genèse* 15:2.
- `**ʾEl ʿElyon**` — deux mots, les deux en gras. Combiné : `**YHWH** **ʾEl ʿElyon**`. Premier emploi *Bereshit* 14.
- `**ʾEl Roʾi**` — deux mots, les deux en gras. Premier emploi *Genèse* 16:13.
- `**Kohen**` / `**kohen**` / `**kohen gadol**` (pluriel *kohanim*, qui a sa fiche). Premier emploi *Genèse* 14:18.
- `**malʾakh**` (pluriel *malʾakhim*, qui a sa fiche) — combiné : `**malʾakh** **YHWH**`. Premier emploi *Genèse* 16:7.
- `**shaliaḥ**` (pluriel *shliḥim*, qui a sa fiche)
- `**shifḥah**` (pluriel *shefaḥot*, qui a sa fiche) — la servante qui appartient à une maison, souvent celle d'une **ʾishshah**. *ʾamah* désigne ==les mêmes femmes== : Bilhah est l'une et l'autre en *Genèse* 30:3-4, Hagar aux chapitres 16 et 21. Première apparition *Genèse* 12:16, au pluriel et parmi les biens que Pharaon donne. ==Locus== *Genèse* 16:1 — Hagar, où le mot engage le récit.
- `**ʾemunah**` / `**ʾEmunah**` (nom) — forme verbale : `**ʾemuna**` (sans h — délibéré, ne pas corriger). Premier emploi *Genèse* 15:6.
- `**tsedaqah**` / `**tsedaqah u-mishpat**` — le construit apparié, couple constitutif du droit divin, déclaré ici comme **yirʾat YHWH** l'est sous **yirʾah**. Premier emploi *Genèse* 15:6.
- `**berit**` / `**Berit**` — intraduisible depuis le 8 septembre 2026 : la structure d'engagement (בְּרִית). Non « alliance », qui suggère un contrat entre égaux : la **berit** de *Bereshit* 15 est ==unilatérale== — **YHWH** seul passe entre les morceaux, et Avraham dort. L'hébreu la ==coupe== le plus souvent (*karat berit*, *Genèse* 15:18) et la ==fait tenir debout== quatorze fois (*heqim*, de *qum*, avec Noaḥ et en *Genèse* 17). Celle du [[Sinai]] porte une condition (*Exode* 19:5), et *Genèse* 17:14 aussi : « unilatérale » vaut pour *Genèse* 9 et 15, non pour toutes. L'origine du mot est inconnue. ==La pratique avait déjà tranché== : le corpus l'écrivait en gras 65 fois pour 59 « alliance », et le §3.2 disait encore l'inverse.
- `**tsedeq**` — intraduisible : l'ordre juste cosmique (צֶדֶק). Le §3.2 le déclarait déjà, ==sans que le §2.5 le liste== — donc le pipeline ne savait pas le résoudre et il sortait en or sans fiche. Oubli de liste corrigé le 8 septembre 2026. Ses trois dérivés y étaient, eux : **tsaddiq**, **tsedaqah**, et le rendu du couple **tsedaqah u-mishpat**.
- `**tsaddiq**` (pluriel *tsaddiqim*, qui a sa fiche). Premier emploi *Genèse* 6:9.
- `**rashaʿ**` (pluriel *reshaʿim*, qui a sa fiche). Premier emploi *Genèse* 18:23.
- `**ḥesed**`. Premier emploi *Genèse* 19:19 ; traitement définitif (plus ample) réservé à son locus central — *Exode* 34:6-7 et *Ruth*.
- `**shalom**` — intraduisible depuis le 26 septembre 2026 : ==l'état d'une
  chose à qui l'on a rendu ce qui lui manquait== (שָׁלוֹם). ==237 emplois==, sans
  lettre augmentée. Non « la paix », qui en français dit ==ce qui ne se passe
  pas== — pas de guerre, pas de trouble : le **shalom** dit ==ce qui est là==, le
  compte complet, rien qui manque. ==On peut avoir la paix dans une maison vide ;
  on ne peut pas y avoir le **shalom**.==
  ==Ce qui décide est la morphologie, non le contexte.== La racine ש־ל־ם donne au
  piel *shillem* — ==restituer== —, `7999 a`, 89 emplois à cette forme : c'est un mot ==de
  droit==, celui de *shalem yeshallem* en *Shemot* 22:5, l'incendiaire qui
  rembourse. ==Le mot appartient donc à la famille de la réparation==. *(Cette puce
  ajoutait qu'un **shalom** est « plus souvent un après qu'un avant » : aucun
  compte ne le montre, retiré le 23 décembre 2026.)*
  D'où la question qu'on pose à qui revient : *ha-**shalom** lekha ?* n'est pas
  « vas-tu bien ? » mais ==« est-ce que tout y est ? »==. C'est une question
  d'==inventaire==, et c'est pourquoi la Shounamite y répond *« **shalom** »*
  avec son fils mort à l'étage (*2 Melakhim* 4:26) — elle ==refuse de déclarer un
  manque qu'elle vient faire combler==.
  ⚠️ ==`Avshalom` n'est pas une forme de ce mot== : c'est un **Shem**, celui du
  fils de David — *« mon père est **shalom** »* —, et il relève du §2.10. Une
  conversion en masse l'emporterait ; la passe du 26 septembre s'est faite par
  ==liste blanche==, comme celles du *pe* et de l'alef.
  ==Le construit ne s'absorbe pas — décision de l'auteur du 26 septembre 2026.==
  Là où **ʿolam** translittère le construit en entier — `**le-ʿolam**`, `**ʿad-ʿolam**` —, **shalom** garde ==la préposition en français== et ne met en
  or que le nom : *Bereshit* 15:15 écrit `en **shalom** (*beshalom* /
  בְּשָׁלוֹם)`, et non la forme absorbée. ==Le lecteur touche ainsi le lemme nu== et
  arrive sur la fiche sans passer par une forme fléchie.
  ==Les deux règles coexistent donc, et c'est assumé.== Elles ne portent pas sur
  la même chose : les construits d'**ʿolam** sont ==des locutions figées== que le
  corpus emploie comme des blocs — *leʿolam* n'est pas « vers l'**ʿolam** », c'est
  un adverbe. *Beshalom* n'est pas figé : c'est le nom avec sa préposition, et le
  français peut la porter sans rien perdre. ==Ce qui décide n'est pas la
  cohérence des règles entre elles, c'est ce que chaque mot fait.==
  ==Une seule occurrence== était concernée dans tout le corpus, en fichier
  verrouillé, et elle est reprise.
- `**tov**` — intraduisible : ce qui est ==pleinement ajusté à sa destination== dans l'ordre cosmique. Le mot part du goût, de la qualité, de l'usage, et monte jusqu'au bien moral (*Amos* 5:14) : ni « beau » ni « moralement bien » n'en disent la taille. Opposé fonctionnel : **raʿ**. Premier emploi *Genèse* 1:4.
- `**tov meʾod**` / `**tōv məʾod**` — le construit de *Genèse* 1:31, employé ==une seule fois== dans *Bereshit* 1 : non sur une œuvre, mais sur ==le cosmos entier dans sa totalité intégrée==. *Meʾod* n'y est pas un adverbe d'intensité mais la marque de la plénitude atteinte.
- `**tov wa-raʿ**` / `**Tov wa-raʿ**` — le construit de l'arbre (*etz hadaʿat tov waraʿ*, *Genèse* 2:9) : les deux graphies, car il ouvre parfois la phrase. Ce que l'arbre propose n'est pas un contenu de plus mais ==une modalité== — juger l'ordre depuis le dehors au lieu d'y participer. Et le couple est un ==mérisme== (§4.5) : nommer les deux bouts pour dire tout ce sur quoi un verdict peut se prononcer.
  ==Ces deux construits ont leur puce, et il a fallu la leur donner.== Ils vivaient dans celle de **tov**, donc le pipeline les tenait pour des ==formes== de ce lemme — *la première citée est le lemme, les suivantes y retombent*. Leurs fiches, `lexique/tov-meʾod.md` et `lexique/tov-varaʿ.md`, ==n'atteignaient donc aucun lecteur== : toucher le mot ouvrait la fiche de **tov**. Relevé le 12 septembre 2026 par le contrôle « Fiches sans entrée de glossaire », qui les signalait sans que personne n'aille voir pourquoi. Même raison pour `**basar ʾeḥad**`, à qui sa puce a été donnée le même jour.
- `**raʿ**` / `**raʿat**` (pluriel *raʿim*, qui a sa fiche). Première apparition de ce lemme (7451 a) *Genèse* 6:5. ==Locus== *Genèse* 2:9 — où le mot paraît sous 7451 b, ==celui du construit== **tov wa-raʿ**, qui a sa propre fiche.
- `**ḥataʾ**` — rater sa cible, manquer sa marque. ==Le premier verbe intraduisible de l'ONT== : décision du 25 août 2026, prise en connaissance du précédent qu'elle ouvre. Pendant exact de **raʿ** — **ḥataʾ** est l'acte, **raʿ** est l'état. Première apparition du ==verbe== (2398) *Genèse* 20:6. ==Locus== *Genèse* 4:7 — mais ce verset porte le ==nom== **ḥattaʾt** (2403 b), non le verbe : les deux se répondent et le document les déclare à part.
- `**ḥattaʾt**` / `**ḥataʾah**` (pluriel *ḥattaʾim*, qui a sa fiche) — les formes nominales de **ḥataʾ** : le manquement devenu une chose qu'on peut nommer, et qui en *Genèse* 4:7 se tapit à la porte. ==**ḥataʾah** ne paraît que deux fois== dans le texte hébreu, *Exode* 34:7 et *Ésaïe* 5:18 ; *Genèse* 18:20 porte *ḥattaʾtam*, donc **ḥattaʾt**. Premier emploi *Genèse* 4:7.
- `**davar**` (pluriel *devarim*, qui a sa fiche) — combiné : "le **davar** de **YHWH**". Premier emploi *Genèse* 11:1.
- `**ʿirin**` — araméen : les éveillés, les gardiens (עִירִין). Jamais "Veilleurs". Pluriel uniquement dans les textes araméens (*Sefar Gibbaraya*, *Ḥanokh*).
- `**keruv**` (pluriel *keruvim*, qui a sa fiche) — intraduisible : ==le gardien du seuil== (כְּרוּב / כְּרֻבִים). Une ==catégorie d'êtres==, non un nom propre — même famille que **malʾakh** et **ʿirin** : défini par la fonction qu'il tient, non par un nom. Non « chérubin », dont l'imagerie a fait un enfant ailé : le **keruv** garde une limite qu'on ne franchit pas — le chemin de l'arbre de la Vie, le voile du Mishkan, le trône. Premier emploi *Genèse* 3:24. ==Décision de l'auteur du 16 décembre 2026 : un intraduisible, non un **Shem**.==
- `**gibbarayaʾ**` — araméen : les puissants, les démesurés (גבריא). Jamais "géants". Lien lexical avec les **gibborim** de *Genèse* 6:4.
- `**parashah**` (pluriel *parashiyyot*, qui a sa fiche) — intraduisible : la division native du texte hébreu (פָּרָשָׁה), faite d'un ==blanc== laissé par le scribe et non d'un numéro. De *parash* (פרש) — rendre distinct. La *petuhah* ouvre sur une ligne neuve, la *setumah* laisse neuf espaces au milieu de la ligne. Attestée dans les rouleaux de la mer Morte, donc ==mille ans avant== les chapitres de Stephen Langton (XIIIᵉ s.), qui sont posés *sur* le texte quand la **parashah** est *dans* le texte. C'est le nom ONT d'une unité — elle se ferme quand une fonction s'accomplit, comme un blanc de scribe. Jamais « chapitre » : voir §2.3. Pluriel *parashiyyot* (פָּרָשִׁיּוֹת) — décision de l'auteur du 16 décembre 2026 : le yod porte un dagesh fort, et la réforme écrit le redoublement propre au mot. Le corpus écrivait *parashiot*.
- `**basar**` — intraduisible : la chair en tant qu'==existence incarnée, fragile et partagée== (בָּשָׂר). Non « chair » au sens moral que le français a pris — ce n'est ni le contraire de l'esprit ni le siège du désir : c'est ==ce par quoi on est un vivant parmi les vivants==, ce qui meurt et ce qui peut ressusciter. C'est ce qu'un **malʾakh** n'a pas, et c'est pourquoi il ne peut ni mourir ni transformer ce qui meurt. Première apparition *Genèse* 2:21 — *wayisgor basar tachtenah*, où le mot ne dit encore que la chair du corps. ==Locus== *Genèse* 2:23 (*basar mibesari*) : c'est là qu'il porte, et c'est là que la traduction se décide.
- `**basar ʾeḥad**` — intraduisible depuis le 12 septembre 2026 : le construit
  de *Genèse* 2:24 (בָּשָׂר אֶחָד), déclaré à part comme **tov wa-raʿ** et
  **tsedaqah u-mishpat** le sont, et pour la même raison — ==le couple dit ce
  qu'aucun des deux mots ne dit seul==. Non « une seule chair », qui fait du
  couple ==un objet== là où l'hébreu déclare ==une parenté== : « os de mes os et
  **basar** de mon **basar** » est la formule par laquelle Lavan reconnaît
  Yaʿaqov, Yehudah plaide pour Yosef, et les tribus proclament David — elle veut
  dire ==nous sommes de la même maison==, et le droit familial l'emploie de même
  (*sheʾer besaro*, *Lévitique* 18:6). C'est pourquoi le verset ==commence par
  une sortie== : on n'entre pas dans une parenté sans laisser celle où l'on
  était. Et l'unité est **ʾeḥad**, celle qui compose, non *yaḥid*, celle qui
  exclut. Premier emploi *Genèse* 2:24.
- `**lev**` / `**Lev**` / `**levav**` — intraduisible depuis le 11 septembre 2026 :
  ==le lieu où l'on décide== (לֵב / לֵבָב). Non « cœur » : le français en a fait le
  siège du sentiment, quand l'hébreu en fait aussi, et surtout, celui de ==la délibération==. Il ressent
  (*Genèse* 6:6, *Proverbes* 15:30), et il décide. C'est
  dans son **lev** qu'on se dit une chose à soi-même, qu'on arrête un dessein,
  qu'on se raidit. Le **lev** de Pharaon ne s'attendrit pas et ne s'émeut pas —
  ==il se durcit==, c'est-à-dire qu'il cesse de pouvoir changer d'avis. Deux
  formes pour un mot : `lev` et `levav`, que l'hébreu emploie indifféremment.
  ==Ne pas confondre avec ses faux voisins== — *levado* (לְבַדּוֹ, « seul ») vient
  de *bad*, et *levenah* (לְבֵנָה, « brique ») de *laban* : ==la ressemblance est
  dans notre translittération, pas dans la racine==. Locus définitif *Shemot*
  4-14, le **lev** de Pharaon, et *Devarim* 6:5.
- `**davaq**` — intraduisible depuis le 11 septembre 2026 : ==l'adhérence qu'on
  ne défait pas== (דָּבַק). Non « s'attacher », qui dit une proximité qu'on peut
  reprendre : *davaq* colle, et ce qui est collé ne se sépare plus sans
  déchirure. ==C'est le même verbe des deux côtés==, et c'est tout l'enjeu —
  l'**ʾish** qui *davaq* à son **ʾishshah** en *Genèse* 2:24, et Israel qui *davaq*
  à **YHWH** en *Deutéronome* 10:20. Le français sépare en deux registres, le
  conjugal et le religieux, ce que l'hébreu tient d'un seul mot. *Josué* 23
  oppose les deux emplois à quatre versets d'écart. Premier emploi *Genèse* 2:24.
- `**deveq**` (pluriel *devaqim*, qui a sa fiche) — intraduisible depuis le 12 septembre 2026 :
  ==l'endroit où deux choses sont tenues ensemble== (דֶּבֶק). Le nom sort de
  **davaq**, mais ==le témoin le compte à part du verbe==, et l'ONT sépare
  partout où le témoin sépare. Non « la colle », qui est un produit qu'on
  achète au pot : un **deveq** n'existe que ==là où deux choses sont déjà l'une
  contre l'autre==. Le verbe dit ==que ça tient==, le nom dit ==où==. Trois
  occurrences en tout : les *devaqim* d'une cuirasse, là où la flèche passe
  (*1 Rois* 22:34, repris en *2 Chroniques* 18:33), et la soudure qu'un fondeur
  déclare **tov** (*Ésaïe* 41:7).
- `**qahal**` / `**Qahal**` — intraduisible : l'assemblée ==convoquée par une autorité== (קָהָל). Non « assemblée » ni « communauté », qui laissent croire à une réunion qu'on décide : au **qahal** on ==est appelé==. C'est le mot du jour du [[Sinai]] (*Deutéronome* 9:10, *yom ha-qahal*), et c'est celui que le grec rendra par *ekklēsia*. 123 emplois.
  ==Le verbe s'écrit exactement comme le nom==, et il est déclaré ici plutôt qu'à part : `6950`, 38 emplois, pas une lettre de différence. Ce n'est pas la contrainte d'outil de **malakh** — c'est ==un fait de la langue==, et il dit ce que le mot veut dire : le **qahal** n'existe pas avant qu'on l'ait convoqué, donc ==l'acte et la chose portent le même nom==. Le hiphil *vayaqhel* a pour sujet ==celui qui appelle==, le niphal *vayiqahalu* ==ceux qui viennent== : la langue sépare les deux rôles que le français fond dans « s'assembler ».
  `**qehillah**` (קְהִלָּה) suit la même racine — ==deux emplois en tout==, trop peu pour porter une distinction, et signalés comme tels.
- `**ʾeḥad**` — intraduisible : le nombre un (אֶחָד), que ==l'ONT lit comme l'unité qui compose==. C'est une lecture, et elle se dit comme telle au lecteur : les dictionnaires donnent simplement « un », et *Deutéronome* 17:6 l'emploie pour un seul témoin. *Exode* 26:6 et *Ézéchiel* 37 montrent l'autre emploi, plusieurs choses jointes en une. L'unique irremplaçable se dit *yaḥid* (יָחִיד), douze fois. C'est le mot de *basar eḥad* en *Genèse* 2:24 — deux qui deviennent un sans cesser d'être deux — et c'est celui du *Shema*. Un fleuve unique dont les eaux coulent en plusieurs canaux : les canaux ne multiplient pas le fleuve. Premier emploi *Genèse* 1:5 (*yom eḥad*).
- `**kli**` / `**Kli**` (pluriel *kelim*, qui a sa fiche) — intraduisible : ==ce qui est apte à recevoir== (כְּלִי). ==L'origine du mot n'est pas établie== : on l'a tiré de כלה, mener à terme, ou de כול, contenir. Il se dit d'un arc, d'un bijou, d'un habit : ce qu'il demande est « à quoi cela sert-il ? ». Non « vase » ni « récipient », qui disent un contenant passif qu'on remplit : un **kli** est ==constitué pour==, et son aptitude décide de ce qu'il peut recevoir. C'est le mot des ustensiles du Mishkan — *klei ha-qodesh*, mis à part non par leur matière mais par leur destination. Il commande toute la question de l'**ʿolam** : ce qui change le régime de perceptibilité n'est pas la chose regardée, c'est ==le **kli** qui regarde== — lecture de l'ONT, qu'aucun verset n'écrit : le mot ne voisine avec **ruaḥ** qu'en *Osée* 13:15, pour le vent. Pluriel *kelim*. Locus définitif *Shemot* 25-31, les **kelim** du Mishkan.
- `**ḥuqqah**` / `**Ḥuqqah**` (pluriel *ḥuqqot*, qui a sa fiche) — intraduisible : ==l'ordonnance permanente== (חֻקָּה). De *ḥaqaq* (חָקַק) — ==graver, inciser dans la pierre==. *(La forme de base
  n'est pas attestée dans le témoin, qui n'en porte que des dérivés :
  `מְחֹקֵק` le législateur, `חֲקֻקִים` gravés, `מְחֻקָּק` inscrit. C'est une forme
  de dictionnaire, et elle est gardée comme telle.)* Non « loi » ni « décret » : ce qui est gravé ==tient de soi-même==, on ne le rediscute pas, et le reste s'y appuie. Son jumeau masculin, *ḥoq* (חֹק), a le même sens de départ et ses emplois à lui : la part qui revient à quelqu'un, la limite qu'on ne passe pas. ==La différence ne se force pas== : aucun verset ne porte les deux (mesuré le 23 décembre 2026), et *Jérémie* 31:35-36 dit l'un puis l'autre de la même chose. C'est le nom ONT des énoncés permanents du corpus, et le pluriel donne son nom au dossier.
  ==Le mot s'ouvre partout==, même quand il nomme le texte qu'on est en train de
  lire : décision de l'auteur du 30 décembre 2026 (« Tout mot translittéré
  s'ouvre », avant le §2.5 bis). La règle inverse, du 8 septembre, est retirée.
- `**tevel**` — intraduisible : la terre ==en tant qu'elle est habitée et
  productive== (תֵּבֵל). Non « le monde », qui importe le *kosmos* grec — un tout
  ordonné qu'on contemple du dehors —, ni « l'univers ». Le mot ==ne prend jamais
  l'article== : il fonctionne comme un nom propre, et l'hébreu l'apparie à
  *ʾeretz* dans le parallélisme poétique sans que les deux se confondent. C'est
  ==la troisième terre== du corpus : l'**ʾeretz** est le domaine, l'*ʾadamah* est
  le sol qu'on travaille, le **tevel** est l'étendue en tant qu'elle porte des
  vivants. Les rendre tous trois par « terre » ferait disparaître deux
  distinctions que la langue tient. Premier emploi *1 Samuel* 2:8.
- `**shamayim**` — intraduisible depuis le 12 septembre 2026 : ==ce qui se
  déploie au-dessus== (שָׁמַיִם). ==Le mot n'a pas de singulier==, et c'est la
  première chose à savoir : l'hébreu ne dit jamais « un ciel ». Non « le Ciel »
  au sens où le français en a fait ==une destination après la mort== — c'est une
  couche tardive, et le §4.7 la filtre. Le **shamayim** est ==ce qu'on voit en
  levant les yeux==, et c'est là que le *raqiaʿ* est tendu. Le §6.3 en tire une
  conséquence de traduction : ==on ne compte pas les Cieux== — le chiffre est une
  spatialisation, et l'ONT rend ce que la zone fait, non le rang qu'elle occupe.
- `**ʾeretz**` / `**ʾèřèts**` — intraduisible depuis le 12 septembre 2026 : ==le domaine où
  l'on tient== (אֶרֶץ). Non « la Terre » au sens de la planète, qui est moderne
  et qu'aucun hébreu ancien n'a pensée. ==Le même mot dit le pays d'un peuple et
  l'étendue sous les Cieux==, et le français doit choisir à chaque verset :
  *eretz Kenaʿan* est un pays, *ha-shamayim veha-ʾeretz* est la totalité. 2504
  emplois — ==l'un des mots les plus fréquents du corpus==.
  ==Le mot d'or s'écrira *ʾèřèts*==, décision de l'auteur du 23 décembre 2026 :
  le tsade se rend `ts` ici comme partout, et le `tz` était une exception que
  rien n'écrivait. La fiche est renommée avec les autres mots d'or.
- `**ʾadamah**` — intraduisible depuis le 12 septembre 2026 : ==le sol qu'on
  travaille et dont on est fait== (אֲדָמָה). Non « la terre » : c'est ==la glaise
  cultivable==, celle qu'on ouvre et qui rend. ==Le texte fait entendre la
  parenté avec **ʾadam**==, sans que l'origine des deux mots soit certaine, et
  c'est tout le §3.2 : l'**ʾAdam** tient son nom de ce dont il est
  tiré. C'est l'*ʾadamah* qui est frappée en *Bereshit* 3, pas l'**ʾeretz** —
  ==ce n'est pas le domaine qui est atteint, c'est ce qui nourrit==.
  ==Les trois terres sont désormais intraduisibles ensemble==, sur décision de
  l'auteur du 12 septembre : l'**ʾeretz** est le domaine, l'**ʾadamah** est le
  sol, le **tevel** est l'étendue en tant qu'elle porte des vivants. Les rendre
  tous trois par « terre » faisait disparaître deux distinctions que la langue
  tient, et en rendre deux seulement laissait le lecteur voir un mot d'or à côté
  d'un mot français ==là où l'hébreu les oppose dans le même verset==.
- `**seter**` — intraduisible : ==le couvert, l'endroit d'où l'on n'est pas vu==
  (סֵתֶר). De *satar* (סָתַר) — se dérober à la perception. Non « secret », qui en
  français désigne ==un contenu qu'on retient== : le **seter** n'est pas une
  information, c'est ==une position==. On est *ba-seter*, à couvert — et c'est de
  là que **YHWH** parle à Mosheh, comme c'est de là que le méchant tend son
  embuscade : ==le mot ne juge pas ce qui s'y tient==. Premier emploi *Devarim*
  13:7.
- `**nistar**` (pluriel *nistarot*, *Nistarot*, qui a sa fiche) — intraduisible : ==ce qui est
  structurellement voilé== (נִסְתָּר). Niphal de *satar* : non pas ce qu'on a
  caché, mais ==ce qui se dérobe de soi-même== — la forme passive ne désigne
  aucun acte de dissimulation. Non « les mystères » (catégorie des cultes
  hellénistiques : un savoir réservé à des initiés) ni « les choses secrètes »
  (qui suggère un contenu qu'on pourrait divulguer). Le §1 emploie déjà la
  majuscule pour ==le quatrième mode de la Kenesset==, d'après *Deutéronome* 29:28 —
  *hanistarot laYHWH ʾEloheinu* : ce qui est voilé appartient à **YHWH**, et
  ==cela reste vrai après qu'on l'a vu==. La forme minuscule vaut pour le concept
  partout ailleurs.
- `**maqom**` / `**Maqom**` / `**ha-Maqom**` — intraduisible : ==le lieu où une chose tient debout== (מָקוֹם). De *qum* (קוּם) — se lever, prendre position ; c'est la racine du relèvement. Non « lieu » au sens d'un emplacement, ni *topos* au sens grec d'un contenant ==indifférent à ce qu'il contient== : le **maqom** est ==actif==, il maintient debout ce qui s'y trouve. Composé `**ha-Maqom**` — ==le Lieu== —, titre divin : **YHWH** est le **maqom** du monde, et le monde n'est pas son **maqom**.
- `**ḥozeh**` / `**Ḥozeh**` — intraduisible : ==celui qui contemple ce qui reste voilé== (חֹזֶה). De *ḥazah* (חָזָה) — contempler, percevoir dans la vision. ==Distinct du **roʾeh**==, le voyant, et c'est toute la question. La Septante les fond à moitié — elle garde souvent un mot de regard, *blepōn* ou *horōn* —, et le grec de la *Berit Hadashah* n'a plus que *profētēs*, effaçant ==la gradation de profondeur== dans l'accès visionnaire. Le **roʾeh** voit ; le **ḥozeh** ==pénètre==. Écrire « hozeh » effacerait le point que le §2.9 met sous le het.
- `**roʾeh**` / `**Roʾeh**` — intraduisible : ==celui qui voit== (רֹאֶה), le titre du voyant. Participe de *raʾah* (רָאָה) — voir —, avec l'==alef==. Le témoin le numérote à part, `7203 a`, et ses cinq emplois sont tous en *1 Shemuel* 9 : on va le trouver chez lui, les filles du puits savent où il est, et il se présente — *ʾanokhi ha-roʾeh*. Le narrateur s'arrête même pour prévenir que ==celui qu'on appelle aujourd'hui **naviʾ** s'appelait autrefois **roʾeh**== (9:9). Non « voyant » au sens de la voyance : le **roʾeh** ne devine pas, il voit ce que **YHWH** lui montre. Il se tient ==du côté de la vision==, avec le **ḥozeh**, qui pénètre ce qui reste voilé.
- `**roʿeh**` / `**Roʿeh**` (pluriel *roʿim*, qui a sa fiche) — intraduisible : ==celui qui conduit le troupeau== (רֹעֶה), le berger. Participe de *raʿah* (רָעָה) — paître —, avec l'==ayin==. Le témoin le range sous `7462 b`, qui compte ==91 emplois== comme titre ou nom. C'est le métier de Hevel (*Genèse* 4:2), le titre que les rois du Proche-Orient se donnaient, et celui que **YHWH** prend pour lui (*Tehilim* 23:1). Non « pasteur », qui en a fait une charge d'Église. Une des ==cinq dimensions du **naviʾ**==, avec le **shaliaḥ**, le **ḥozeh**, le **mevasser** et le **moreh**.
  ==Cette puce faisait des deux mots un seul== — *« deux verbes que l'hébreu écrit pareil »*. C'était faux : רֹאֶה porte un ==alef==, רֹעֶה un ==ayin==, et le témoin les numérote à part. La phrase venait d'une réponse transcrite, non des notes de l'auteur, qui séparaient déjà le berger du voyant ; et la passe des demi-anneaux du 8 septembre 2026 avait donné au voyant l'ayin du berger. ==Le profil de [[Haran]] et [[Ḥaran]]==. Décision de l'auteur du 16 décembre 2026 : deux intraduisibles, deux fiches.
  ==La parenté reste, comme lecture et non comme fait.== Les deux mots ==se ressemblent à l'oreille==, et la ressemblance dit quelque chose de vrai : le berger voit le chemin avant que le troupeau n'y marche. Un « pasteur » qui ne voit rien n'est pas un **roʿeh**, c'est un gestionnaire.
- `**mevasser**` / `**Mevasser**` — intraduisible : ==celui qui porte l'annonce d'une chose déjà accomplie== (מְבַשֵּׂר). De *basar* (בָּשַׂר) — annoncer une bonne nouvelle ; les mêmes lettres que **basar**, la chair, mais ==deux racines que les dictionnaires séparent== : l'image d'un corps qui court est belle, elle n'est pas une étymologie. La nouvelle est presque toujours bonne ; en *1 Samuel* 4:17, elle ne l'est pas. Non « évangéliste » (métier tardif) : le **mevasser** est le crieur qui apporte ==la victoire déjà remportée== à ceux qui ne la savent pas encore.
- `**moreh**` / `**Moreh**` — intraduisible : ==celui qui pointe du doigt la direction== (מוֹרֶה). De *yarah* (יָרָה) — indiquer, viser. ==Même racine que *Torah*==, et c'est ce qui la découvre : la *Torah* n'est pas d'abord un code, c'est ==une direction indiquée==. Non « docteur » ni « enseignant » (savoir transmis) : le **moreh** enseigne depuis la **daʿat**, ==il a visité le territoire dont il donne la carte==.
- `**laqaḥ**` / `**Laqaḥ**` — intraduisible : ==la saisie souveraine== (לָקַח). Prendre, saisir, emmener. Non « appeler » ni « choisir », qui laissent au saisi une part d'initiative : le **laqaḥ** ==ne se négocie pas==. C'est le mode de constitution du **naviʾ** — il n'est pas quelqu'un qui décide de prophétiser, il est ==celui sur qui la main s'est posée==. Écrire « lakach » manquerait deux lettres : le ==qof== veut `q`, et la finale est un ==het==.

- `**ʾEl Shaddai**` — deux mots, les deux en gras. Même traitement qu'**ʾEl ʿElyon** et **ʾEl Roʾi**. Premier emploi *Genèse* 17:1.
- `**milah**`. Premier emploi *Bereshit* 17.
- `**goy**` (pluriel *goyim*, qui a sa fiche) — forme construite : *goyei* → toujours **goyim**, jamais "nations"
- `**ʿorlah**` / `**ʿarel**` / `**ʿarelim**`
- `**mishpat**` (pluriel *mishpatim*, qui a sa fiche). Premier emploi *Bereshit* 18.
- `**shofet**` (pluriel *shoftim*, qui a sa fiche). Première apparition du lemme *Genèse* 16:5, sous la forme verbale *yishpot*. ==Locus== *Genèse* 18:25, où le participe devient un titre : *shofet kol haʾarets*.
- `**ʿolam**` — intraduisible : ==un temps dont on ne voit pas le bout==, devant comme derrière. L'ONT l'entend depuis *ʿalam*, être caché ; l'origine du mot est discutée, et on le dit au lecteur — la limite temporelle que le regard humain ne peut pas discerner. **Règle de rendu en corps de texte : translittérer le construit en entier** — `**berit-ʿolam**`, `**ʾaḥuzzat-ʿolam**`, `**le-dorot-ʿolam**`, `**ʿad-ʿolam**`, `**le-ʿolam**`, `**me-ʿolam**`. Premier emploi *Genèse* 3:22 (*weḥai leʿolam*).
- `**Sheʾol**` — intraduisible : le domaine des morts dans l'attente (שְׁאוֹל). Jamais « enfer » ni « séjour des morts » édulcoré. Le gras porte l'apostrophe de l'alef, comme la translittération. Premier emploi *Toledot Adam ve-Ḥawwah*.
- `**teshuvah**` — intraduisible : le retour, le réalignement vers la présence quittée (תְּשׁוּבָה). ==Dans la Bible hébraïque, c'est le verbe *shuv* qui porte ce sens== ; le nom, huit emplois, y dit le retour chez soi, le retour de l'année ou une réponse, et ne prend le sens plein que chez les rabbins. Jamais « repentance » ni « pénitence ». Premier emploi *Toledot Adam ve-Ḥawwah*.
- `**ha-satan**` — intraduisible : l'accusateur, la *fonction* d'accusation du Conseil Divin (הַשָּׂטָן). L'article « ha- » marque la fonction ; il est là 17 fois sur 27, dans *Job* 1-2 et *Zacharie* 3. ==En *1 Chroniques* 21:1 il disparaît==, et le mot y devient un nom. Jamais un dieu rival. Traitement définitif à *Iyov*. Premier emploi *Toledot Adam ve-Ḥawwah*.
- `**tevilah**` — intraduisible : l'immersion de retour, passer par les eaux pour se retourner vers la source (טְבִילָה). Non « baptême » ni simple « bain ». Premier emploi *Toledot Adam ve-Ḥawwah*.
- `**merkavah**` — intraduisible : le trône-char de **YHWH** **ʾElohim** vu en vision (מֶרְכָּבָה). Le mot est d'abord ==celui du char ordinaire==, 44 emplois, et *Ézéchiel* ne l'écrit jamais : c'est Ben Sira (49:8) qui nomme ainsi sa vision, puis la Mishna. Premier emploi en corps de texte : *Toledot Adam ve-Ḥawwah*.
- `**Nefilim**` — intraduisible : les êtres nés du franchissement des domaines (נְפִלִים). De *napal* (נָפַל) : tomber. ==L'ambiguïté est maintenue== — ceux qui sont tombés, ceux qui font tomber, les êtres de la chute : le texte ne tranche pas, la traduction non plus. Jamais « géants » (la Septante a lu *gigantes*, et vingt siècles d'imagerie ont suivi ; le mot ne dit pas la taille). Il s'écrit ==en minuscule==, `**nefilim**`, comme **keruvim** et **refaʾim** : c'est une catégorie d'êtres, et la majuscule ne dit plus que ce qui est d'**ʾElohim** (décision de l'auteur du 16 décembre 2026, après cette liste). C'est un pluriel sans singulier attesté dans le corpus. Premier emploi *Genèse* 6:4.
- `**refaʾim**` / `**Refaʾim**` — intraduisible : ==les ombres, ou les êtres d'une stature redoutable== (רְפָאִים). Une ==catégorie d'êtres==, non un nom propre — même famille que **Nefilim** : un vestige de la démesure d'avant, que la coalition de *Bereshit* 14 frappe en descendant. Le mot porte ==deux sens que l'hébreu tient ensemble== — les ombres, les morts (de la racine רפה, s'affaiblir), et une stature redoutable —, et l'ONT ne tranche pas. ==Le témoin les compte à part== : 7496 pour les ombres (*Psaumes* 88:11, *Proverbes* 9:18, *Job* 26:5), 7497 b pour le peuple (*Genèse* 14:5 et 15:20, *Deutéronome* 2-3). Premier emploi *Genèse* 14:5. ==Décision de l'auteur du 16 décembre 2026 : un intraduisible, non un **Shem**.==
- `**gibbor**` (pluriel *gibborim*, qui a sa fiche) — intraduisible : le puissant, celui dont la force brute fait le poids (גִּבֹּר). De *gabar* (גָּבַר) : l'emporter, prévaloir. Non « héros » (catégorie grecque de l'excellence) ni « vaillant » (vertu morale) : le **gibbor** pèse par sa capacité de contrainte, jamais par la sagesse ni par la fidélité. Le corpus écrit aussi `**gibbor**` — deux orthographes du même mot, les deux retombent sur cette entrée. Équivalent araméen : **gibbarayaʾ**, qui donne son titre au *Sefar Gibbaraya*. Premier emploi *Genèse* 6:4.

- `**naviʾ**` (pluriel *neviʾim*, *Neviʾim*, qui a sa fiche) — intraduisible : celui que **YHWH** envoie porter son **davar** dans le temps visible (נָבִיא). Jamais « prophète » au sens courant — devin, annonceur d'avenir : le **naviʾ** ne prédit pas d'abord, il ==lit l'alliance dans l'histoire== et prononce le **mishpat** sur ce qu'il y voit. Sa fonction est celle du **shaliaḥ** (§2.6, note terminologique) : une seule réalité, que le grec a décomposée. Pluriel **neviʾim** ; forme construite dans *Gevurot ha-Neviʾim*, nom ONT du n° 44.
- `**qodesh**` — intraduisible : l'état d'être mis à part pour un office (קֹדֶשׁ). Jamais « sainteté » — l'hébreu ne nomme pas une perfection morale mais une ==assignation==. Forme adjectivale déjà fixée au §3 : **qadosh**.
- `**Ruaḥ ha-Qodesh**` — intraduisible : la **Ruaḥ** en tant qu'elle met à part (רוּחַ הַקֹּדֶשׁ). Jamais « le Saint-Esprit » (§4.7). ==Capitalisée parce qu'elle est la ruaḥ d'**ʾElohim**== (« La majuscule d'un intraduisible », après cette liste), et le composé garde la majuscule sur ses deux termes pleins : `Ruaḥ ha-Qodesh`, jamais `ruaḥ ha-qodesh`. Les trois mots en gras d'un seul tenant, l'article compris. C'est elle qui repose sur le roi promis en *Ésaïe* 11:2 et qui y porte les six capacités ci-dessous.

**Les six ruachim de *Ésaïe* 11:2-3.** *(Pas de titre `####` ici : le
pipeline découpe le document à chaque titre, et un sous-titre fermerait le §2.5
— les formes déclarées en dessous deviendraient invisibles à la jointure, sans
que rien ne le signale. `gevurot` l'a été.)*

Le passage pose une **ruaḥ** unique — celle de **YHWH** — et six capacités
qu'elle porte, appariées trois par trois : `**ḥokhmah**` et `**binah**`,
`**ʿetsah**` et `**gevurah**`, `**daʿat**` et `**yirat YHWH**`. Les six sont
intraduisibles, décision de l'auteur du 20 août 2026, et se balisent partout où
elles paraissent — y compris hors de *Yeshayahu*.

**Six, et non sept.** Le compte de sept vient de la Septante, qui a dédoublé
*yirat YHWH* en *eusebeia* et *fobos* — la piété et la crainte —, et la Vulgate
a suivi. L'hébreu n'a pas ce septième. L'ONT s'en tient à ce que le texte porte.

**Ne pas rendre le couple par une paire de synonymes français.** « Sagesse et
intelligence », « conseil et force » : chaque paire hébraïque oppose deux
opérations distinctes, et les synonymes français les écrasent en une seule.

- `**ḥokhmah**` — intraduisible : la compétence qui fait aboutir (חָכְמָה). Non « sagesse » (contemplation, catégorie grecque) : la **ḥokhmah** est ==opératoire==. C'est elle dont Betsalel est rempli pour bâtir le Mishkan, elle qu'ont le tisserand, le marin, le forgeron. Elle ajuste une chose à sa destination — l'opération dont **tov** est le résultat. Locus définitif *Ésaïe* 11:2.
- `**binah**` — intraduisible : le discernement qui ==sépare entre== (בִּינָה). De *bin*, apparenté à *bein* (בֵּין) — « entre ». Non « intelligence » ni « compréhension » : la **binah** ne saisit pas un contenu, elle trace une frontière — le geste même par lequel **ʾElohim** sépare en *Bereshit* 1. Elle est à la **ḥokhmah** ce que distinguer est à réussir. Locus définitif *Ésaïe* 11:2.
- `**ʿetsah**` — intraduisible : le dessein arrêté (עֵצָה). De *yaʿats* (יָעַץ) — délibérer, résoudre. Non « conseil » au sens d'un avis qu'on donne et qu'on peut ne pas suivre : l'**ʿetsah** est le plan qu'on a ==résolu== de tenir. C'est le terme du Conseil Divin. Locus définitif *Ésaïe* 11:2.
- `**gevurah**` (pluriel *gevurot*, qui a sa fiche) — intraduisible : la capacité d'accomplir (גְּבוּרָה). De *gabar* (גָּבַר) — l'emporter, prévaloir ; même racine que **gibbor**, et c'est la distinction à tenir : le **gibbor** est celui qui pèse, la **gevurah** est le pouvoir de faire aboutir. Non « force » (physique) ni « puissance » (domination). Pluriel *gevurot* : les actes où elle se manifeste — d'où *Gevurot ha-Neviʾim*, le nom ONT du n° 44. Locus définitif *Ésaïe* 11:2.
- `**daʿat**` — intraduisible : le connaître par participation (דַּעַת). De *yada* (יָדַע). Non « connaissance » (un regard extérieur posé sur un objet) : la **daʿat** suppose d'être ==à l'intérieur== de ce que l'on connaît — d'où son emploi pour l'union conjugale en *Genèse* 4:1. C'est la **daʿat** de l'arbre de *Genèse* 2:9 (*etz hadaʿat tov vara*). Locus définitif *Ésaïe* 11:2.
- `**yirʾah**` / `**yirʾat YHWH**` — intraduisible : la reconnaissance de sa place devant ce qui dépasse (יִרְאָה). De *yare* (יָרֵא). Le mot part de la peur (*Psaumes* 55:6, *Jonas* 1:10) et l'ONT y lit surtout une ==posture== : se tenir au rang qui est le sien devant **YHWH**. Même logique fonctionnelle qu'**ʾemunah** et **teshuvah**. *Ésaïe* 11:3 la scelle par un jeu de racines que la traduction perd : *vahariḥo* (וַהֲרִיחוֹ) — « il respirera » — vient de רו״ח, les consonnes mêmes de **ruaḥ**. Les six capacités se referment sur le souffle qui les portait. Locus définitif *Ésaïe* 11:3.
- `**ʿanaw**` (pluriel *ʿanawim*, qui a sa fiche) — intraduisible depuis le 12 septembre 2026 :
  ==celui qui est courbé== (עָנָו). Non « humble » : le français en a fait une
  vertu qu'on cultive et une modestie qu'on affiche, quand l'hébreu dit
  ==une position du corps sous une charge==. Même logique que **yirʾah**, qui
  n'est pas un affect mais une posture — et ==le mot le prouve par sa parenté==
  (voir `**ʿani**` ci-dessous).
  ==Son premier emploi de la Torah est Mosheh==, en *Nombres* 12:3 : *l'**ʾish**
  Mosheh était **ʿanaw** beaucoup, plus que tout l'**ʾadam** sur la face de
  l'*ʾadamah*.* Celui qui est dit le plus courbé de tous est ==celui qui a tenu
  devant Pharaon== : la **ʿanawah** n'est donc pas une faiblesse, et ce n'est pas
  non plus une modestie — c'est ce qui reste quand on ne porte plus son propre
  poids.
- `**ʿanawah**` — intraduisible : ==l'état de celui qui est courbé== (עֲנָוָה).
  Non « l'humilité », qui nomme une disposition morale. Quatre occurrences
  seulement dans tout le témoin, ==aucune dans la Torah== : le mot abstrait est
  tardif, la chose est ancienne.
- `**ʿani**` (pluriel *ʿaniyyim*, qui a sa fiche) — intraduisible : ==celui que l'on a courbé== (עָנִי).
  Non « le pauvre » ni « l'affligé », qui nomment une condition économique ou un
  état d'âme.
  ==C'est la même racine que **ʿanaw**, et c'est tout l'enjeu.== Le français
  sépare une vertu — être humble — d'une condition — être pauvre, être affligé ;
  ==l'hébreu n'a qu'un seul mot==, parce que ==la posture est la même== : on est
  courbé, que la vie vous ait courbé ou qu'on se soit courbé soi-même. Traduire
  par deux mots français fait disparaître ce que la langue tient ensemble.
- `**ʿoni**` — intraduisible : ==la courbure elle-même== (עֳנִי), ce sous quoi
  l'on ploie. Premier emploi *Genèse* 16:11, et il n'est pas anodin : **YHWH**
  dit à Hagar avoir entendu son **ʿoni** — ==la **shifḥah**, pas la maîtresse==.
- `**ʿanah**` — intraduisible : ==courber, faire ployer== (עָנָה). ==À ne pas
  confondre== avec son homographe *ʿanah* (6030), « répondre », qui est une autre
  racine et que rien ne distingue à la lettre. Premier emploi *Genèse* 15:13 —
  et c'est la **berit** des morceaux : *ils les **ʿanah**eront quatre cents
  ans*.
  ==Les trois premiers emplois de la famille écrivent une trajectoire==, et il
  faut la voir : Mitsrayim courbe (*Genèse* 15:13), **YHWH** entend la courbée
  (*Genèse* 16:11), et le plus courbé de tous est celui qui affrontera Pharaon
  (*Nombres* 12:3).
- `**gavah**` — intraduisible depuis le 12 septembre
  2026 : ==s'élever, être haut== (גָּבַהּ). ==L'exact opposé de **ʿanaw**==, et
  c'est pourquoi les deux sont déclarés ensemble : l'un est courbé, l'autre se
  dresse. Non « orgueilleux », qui nomme un défaut de caractère — l'hébreu dit
  ==une hauteur==, et la même racine sert pour une montagne, un arbre, un mur et
  un **lev**. *Gavoah* (37 emplois) est ce qui est haut ; *govah* (17) est la
  hauteur elle-même ; *gavah* (34) est le mouvement de s'élever. ==Rien n'y est
  moral tant qu'on ne dit pas ce qui s'élève== : une tour qui monte est *gavoah*
  sans être coupable, et c'est le **lev** qui monte qui l'est.
- `**gavoah**` — intraduisible : ==ce qui est haut== (גָּבֹהַּ), 37 emplois — une montagne, un arbre, un mur, un **lev**. Sa famille est déclarée sous **gavah** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **gavah**.
- `**govah**` — intraduisible : ==la hauteur elle-même== (גֹּבַהּ), 17 emplois. Elle passe à l'intérieur — *govah lev*, *govah ruaḥ* — là où la **qomah** ne passe presque jamais. Sa famille est déclarée sous **gavah** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **gavah**.
- `**gavar**` — intraduisible : ==l'emporter, être le plus fort==
  (גָּבַר). La famille de **gevurah** et de **gibbor**, que le §2.5 déclare déjà,
  et qu'il faut prendre entière. *Gever* (65 emplois) est ==l'homme en tant qu'il
  prévaut== — un autre mot qu'**ʾish**, qui dit la relation, et qu'**ʾadam**, qui
  dit l'espèce. Le verbe paraît 25 fois, et il dit ce que le nom promet.
  ⚠️ ==*Gever* a un homographe, et il est dans la Torah== : `6100`, *ʿEtsyon
  Gever*, le port d'Edom — sept emplois dont *Nombres* 33:35-36 et *Deutéronome*
  2:8. ==Mêmes consonnes, mêmes voyelles== : seul le numéro les sépare.
- `**gever**` — intraduisible : ==l'homme en tant qu'il prévaut== (גֶּבֶר), 65 emplois. ⚠️ *ʿEtsyon Gever* (6100) a les mêmes lettres et les mêmes voyelles. Sa famille est déclarée sous **gavar** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **gavar**.
- `**geveret**` — intraduisible : ==celle qui l'emporte dans sa maison== (גְּבֶרֶת),
  9 emplois. C'est ==le mot de *Bereshit* 16==, où il paraît trois fois et
  s'apparie à **shifḥah** : Hagar change de sphère, et les deux mots nomment les
  deux bouts du rapport.
  ==Cette puce disait `gevirah`, et c'était deux mots fondus en un.== Le témoin en
  porte trois que rien ne distingue à l'oreille : `1404` *geveret*, la maîtresse
  de maison, celle du corpus ; `1377` *gevirah*, ==la dame de la cour==, le plus souvent la mère du roi, une fois
  l'épouse de Pharaon (*1 Rois* 11:19) — une charge
  de cour qu'on démet et qu'on déporte, et qui n'est ==nulle part dans la Torah== ;
  `1376` *gevir*, le masculin, ==deux fois et toutes deux en *Genèse* 27==, *sois
  gevir pour tes frères*. J'avais pris ==la graphie de 1377 et le compte de
  1404== — le profil exact de la faute qui a fondu [[Haran]] et [[Ḥaran]] le
  8 septembre. Relevé et corrigé le 12 septembre 2026 par l'agent qui écrivait la
  fiche.
- `**melekh**` (pluriel *melakhim*, qui a sa fiche) — intraduisible depuis le 12 septembre 2026 :
  ==celui qui règne sur un domaine== (מֶלֶךְ). ==2522 emplois== — l'un des mots
  les plus fréquents du corpus. Non « roi » au sens que le français a pris : le
  **melekh** du Proche-Orient ancien n'est pas Charlemagne, c'est ==le chef d'une
  ville ceinte d'un mur==. *Bereshit* 14 en aligne neuf dans une vallée, et
  ==trois cent dix-huit hommes les défont== — le mot ne dit pas l'étendue, il dit
  ==l'autorité sur un dedans==.
  C'est la forme construite qui vit dans [[Malki-tsedeq]], *melekh* de Shalem et
  **kohen** d'**ʾEl ʿElyon** : ==le seul du corpus à cumuler les deux offices==,
  et c'est ce cumul qui fait tout *Bereshit* 14.
  ==Le verbe `**malakh**` est déclaré ici et non à part==, et c'est une
  contrainte d'outil, non un choix de sens. Le slug du pipeline ôte les
  demi-anneaux : `malakh` le verbe et `**malʾakh**` l'envoyé — deux mots que
  l'hébreu sépare par un alef — retombent sur ==la même clé==. Une fiche propre
  au verbe volerait celle du messager. Il est donc une forme de **melekh**, dont
  la fiche le porte. 347 emplois, et il dit souvent ==l'accession== plus que
  l'exercice : *vayimlokh tachtav*, il régna à sa place, est la formule des
  listes royales.
- `**malkhut**` — intraduisible : ==l'exercice
  et le domaine de la royauté== (מַלְכוּת · מַמְלָכָה · מְלוּכָה). Trois mots
  pour ce que le français dit par « royaume » et « royauté ». ==La répartition est mesurée, et
  elle est grammaticale avant d'être sémantique== — relevée sur les 232 emplois
  du témoin le 12 septembre 2026, les pluriels recomptés le 30 décembre sur la
  morphologie du témoin (un seul sur 91, et 49 sur 117) :

      malkhut     91    1 % de pluriels ·  48 % de suffixes possessifs
      mamlakhah  117   42 %             ·  11 %
      melukhah    24    0 %             ·   0 %

  La **malkhut** est ==la charge== : près d'un emploi sur deux la rattache à
  quelqu'un, et douze sont des formules de datation — *en l'an trois de sa
  **malkhut***. La **mamlakhah** est ==le territoire== : elle se pluralise, elle
  régit *ʾerets* dix-neuf fois, et *Deutéronome* 3:4 la mesure ==en soixante
  villes==. La **melukhah** est ==la fonction en tant qu'elle se transmet== :
  jamais de pluriel, jamais de suffixe, jamais régente, et vingt fois sur
  vingt-quatre exactement `ha-melukhah` — ==un mot qui ne peut grammaticalement
  appartenir à personne==, et dont la moitié des emplois portent un verbe de
  déplacement : elle tourne, on la prend, on la met dans une main, on la ramène.
  ==On compte une mamlakhah en villes, une malkhut en années, et on ne compte
  pas une melukhah du tout.==
  ==L'époque y est pour quelque chose== : `malkhut` se concentre dans les livres
  tardifs, et les *Chroniques* l'écrivent là où *Samuel* écrivait `mamlakhah`, pour
  la même promesse (*2 Samuel* 7:12, *1 Chroniques* 17:11). Mais l'écart n'est pas
  que cela. ==Les Chroniques emploient les
  deux dans le même livre==, et la distinction y tient — zéro pluriel et 57 % de
  suffixes pour l'une, 27 % de pluriels et zéro suffixe pour l'autre.
- `**mamlakhah**` — intraduisible : ==le territoire de la royauté== (מַמְלָכָה), 117 emplois : elle se pluralise, et on la compte en villes. Sa famille est déclarée sous **malkhut** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **malkhut**.
- `**melukhah**` — intraduisible : ==la royauté en tant qu'elle se transmet== (מְלוּכָה), 24 emplois : jamais de pluriel, jamais de suffixe. Sa famille est déclarée sous **malkhut** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **malkhut**.
- `**malkah**` — intraduisible : ==celle qui règne== (מַלְכָּה), 35 emplois.
  À distinguer de `**geveret**`, qui l'emporte ==dans sa maison==, et de
  *gevirah*, qui est ==la dame de la cour, le plus souvent la mère du roi== : trois positions féminines que le
  français range toutes sous « reine », et que l'hébreu tient séparées.

- `**tardemah**` — intraduisible depuis le 20 septembre 2026 : ==la torpeur qui
  tombe== (תַּרְדֵּמָה). Non « sommeil profond », qui est un sommeil qu'on a, ni
  « torpeur », qui dit l'engourdissement sans dire ==d'où il vient==. ==Le témoin
  ne la met jamais avec un verbe de faire== : six de ses sept emplois portent
  *napal* — tomber, faire tomber — et le septième, *Yeshayahu* 29:10, la fait
  ==verser==. Le sujet est toujours ==celui sur qui==, jamais celui qui.
  ==Deux emplois portent des actes constitutifs== : l'**ʾishshah** édifiée pendant
  que l'**ʾAdam** dort (*Genèse* 2:21), et la **berit** des morceaux qui se
  passe sans Avram (*Genèse* 15:12) — il ne marche pas entre les moitiés, il
  regarde après coup. ==Elle n'est pas toujours une faveur== : *Yeshayahu* 29 en
  fait un jugement, *Mishlei* 19:15 la fait tomber par la paresse. Le mot dit
  ==une chose subie==, et le récit décide de ce qu'elle vaut — même neutralité
  que le **seter**.
  ==Ne pas confondre avec *radam*==, le verbe de la même racine : il a ses sept
  emplois à lui et aucun ne recoupe les sept du nom. *Daniel* 8:18 est
  régulièrement cité comme une **tardemah** — ==le nom n'y est pas==.
- `**nakhar**` — intraduisible depuis le 20 septembre 2026 : ==ranger quelqu'un
  du dedans ou du dehors== (נָכַר). Non « reconnaître », qui n'en dit que la
  moitié : ==la même racine fait l'inverse==. *Genèse* 42:7 le montre dans un
  seul verset — Yosef *hikir* ses frères et se *vayitnaker*, « il se rendit
  étranger à eux ». C'est pourquoi la racine donne aussi ==l'étranger== :
  *nokhri* 45 emplois, *nekhar* 36. ==Le français coupe en deux ce que l'hébreu
  tient d'un seul geste.==
  ==L'impératif ne paraît que trois fois, toutes dans *Bereshit*== — *hakker na*,
  « reconnais donc » : Yehudah devant son sceau, [[Yaʿaqov-fils-de-Yitsḥaq|Yaʿaqov]] devant la
  tunique, et [[Yaʿaqov-fils-de-Yitsḥaq|Yaʿaqov]] encore devant Lavan, ==sans savoir que sa propre
  parole condamne Rachel==. Les trois fois, celui qui reconnaît est
  ==rattrapé par ce qu'il portait déjà==.
  38 des 49 emplois sont ==au hiphil== : on ne reconnaît pas passivement, ==on
  fait la reconnaissance==. C'est ce qui le sépare de la **binah** — elle va du
  dehors vers le dedans, lui ==du dedans vers le dehors==.
- `**gazaz**` — intraduisible : ==tondre, retrancher
  ce qui a poussé== (גָּזַז). Non « tondre » au sens du métier : le mot dit
  ==l'acte de séparer d'un vivant ce qu'il a produit==. Le verbe se dit des bêtes
  et des cheveux ; c'est le nom *gez* qui sert aussi pour l'herbe fauchée. *Gez* (4 emplois) est ==la tonte== — la chose
  retranchée ; *gizzah* (7) est ==la toison==, celle que Gidʿon étend sur l'aire.
  La tonte est une fête dans le corpus, et c'est le moment où un troupeau rend
  ce qu'il a fait pousser ==sans qu'on ait à le tuer==.
- `**gez**` — intraduisible : ==la tonte==, la chose retranchée (גֵּז), 4 emplois. Sa famille est déclarée sous **gazaz** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **gazaz**.
- `**gizzah**` — intraduisible : ==la toison== (גִּזָּה), 7 emplois — celle que Gidʿon étend sur l'aire. Sa famille est déclarée sous **gazaz** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **gazaz**.
- `**qum**` — intraduisible : ==se lever, tenir debout== (קוּם). 627 emplois :
  c'est ==l'un des verbes les plus employés du corpus==, et c'est la racine de
  **maqom**, le lieu qui maintient debout ce qui s'y trouve. Non « se lever » au
  sens du réveil : *qum* est ce qui ==prend position==, et c'est pourquoi une
  **berit** ne se conclut pas mais ==se fait tenir debout== — *meqim*, hiphil de
  cette racine (§3.2).
- `**qomah**` — intraduisible : ==la hauteur d'une chose dressée== (קוֹמָה), 45
  emplois. De *qum* : non une mesure abstraite mais ==ce qu'atteint ce qui se
  tient debout==. ==La distinction que cette puce portait d'abord était fausse==, et le témoin
  la dément cinq fois : Golyat, un homme, a un *govah* de six coudées
  (*1 Samuel* 17:4) ; *1 Samuel* 16:7 écrit *gevoah qomato*, où l'adjectif de
  l'un qualifie le nom de l'autre ; et *Ésaïe* 10:33 les met en parallèle
  poétique. ==Aucun critère de référent ne les sépare== — ni homme contre
  montagne, ni mesure chiffrée contre mesure vague.
  ==Ce qui les sépare est ailleurs, et se mesure== : *govah* passe à
  l'intérieur — *govah lev*, *govah ruaḥ*, *govah af* —, la **qomah**
  presque jamais. Sur les versets où chacun paraît avec un mot d'intériorité :
  cinq sur seize pour *govah*, deux sur quarante-trois pour la **qomah**.
  La **qomah** est ==la mesure où l'élévation a lieu==, non l'élévation.
  Relevé le 12 septembre 2026 par l'agent qui écrivait la fiche, contre la
  puce que je venais d'écrire : ==je l'avais déduite au lieu de la mesurer==.
- `**kalah**` / `**kalleh**` — intraduisible depuis le 12 septembre
  2026 : ==mener à son terme== (כָּלָה). ==Cette déclaration retire le rendu que
  le §3.1 lui fixait==, « atteindre leur plénitude » — comme la décision du
  25 août l'avait fait pour **ḥataʾ**. Le motif est le même : le français doit
  choisir entre *achever* et *anéantir*, et ==l'hébreu ne choisit pas==. Le même
  verbe dit les Cieux et la Terre menés à leur terme (*Genèse* 2:1) et un peuple
  mené au sien. *Kalah* le nom (21 emplois) est ==le terme atteint== ; *kalil*
  (15) est ==ce qui est entier==, et c'est le mot de l'**ʿolah** consumée en
  totalité. ==La parenté avec **kli** n'est pas établie==, et *kalil* vient d'une
  racine voisine, כלל, celle de *kol* : cette puce affirmait les deux, corrigé le
  23 décembre 2026 sur les dictionnaires.
- `**kalil**` — intraduisible : ==ce qui est entier== (כָּלִיל), 15 emplois — le mot de l'**ʿolah** consumée en totalité. Sa famille est déclarée sous **kalah** ; il a sa puce pour ouvrir ==sa propre fiche==, comme **tov meʾod** le 12 septembre 2026 : sans elle, le mot ouvrait la fiche de **kalah**.
- `**sar**` (pluriel *sarim*, qui a sa fiche) — intraduisible depuis le 17 décembre 2026, décision
  de l'auteur : ==celui qui tient une charge sur d'autres== (שַׂר), 421 emplois.
  Le chef d'une troupe, d'une ville, d'une corvée — et, dans *Daniel* 10, la
  puissance qui préside à un peuple : *sar Paras*, *sar Yawan*, et
  [[Mikhaʾel]], « l'un des premiers **sarim** ». Non « prince », qui fait
  entendre une naissance là où l'hébreu dit ==une charge==. Premier emploi
  *Genèse* 12:15.
- `**shed**` (pluriel *shedim*, qui a sa fiche) — intraduisible depuis le 17 décembre 2026,
  décision de l'auteur (שֵׁד). ==Deux emplois seulement==, *Deutéronome* 32:17
  et *Psaumes* 106:37 : ceux à qui l'on sacrifie hors de **YHWH**. Non
  « démon », qui vient du *daimōn* grec et en importe la catégorie (§4.7).
- `**tsiyyi**` (pluriel *tsiyyim*, qui a sa fiche) — intraduisible depuis le 17 décembre 2026,
  décision de l'auteur (צִיִּי), 6 emplois : ==ceux qui habitent les lieux
  arides==. *Ésaïe* 13:21 et 34:14, *Jérémie* 50:39 les mettent dans les ruines
  d'une ville jugée ; *Psaumes* 72:9 les fait plier le genou devant le roi.
- `**saʿir**` (pluriel *seʿirim*, qui a sa fiche) — intraduisible depuis le 17 décembre 2026,
  décision de l'auteur (שָׂעִיר) : ==le velu==. ==Le témoin sépare trois
  emplois== : l'homme velu (8163 a, *Genèse* 27), le bouc (8163 b,
  53 emplois), et ceux à qui Israël sacrifiait (8163 c, 4 emplois :
  *Lévitique* 17:7, *2 Chroniques* 11:15, *Ésaïe* 13:21 et 34:14). C'est ce
  dernier emploi que le mot désigne quand il reste en hébreu.

**La majuscule d'un intraduisible — décision de l'auteur du 16 décembre 2026.**
Elle tient en une phrase :

> ==Un intraduisible s'écrit en minuscule, sauf quand il désigne celui
> d'ʾElohim.==

Ses mots : *« je ne le veux en majuscule quand on parle du ruah de Elohim »* ;
pour **nefesh** et **neshamah**, « même logique » ; pour **shem**, **kavod**,
**davar** et **ḥokhmah**, « pareil pour tout » ; et pour les catégories d'êtres,
*« nefilim, kerubim, refaim etc… aucune raison d'être en majuscules »*.

- ==Celui d'ʾElohim prend la majuscule== : sa **Ruaḥ** (*Genèse* 1:2), « ma
  **Ruaḥ** » dans la bouche de **YHWH** (*Genèse* 6:3), **Ruaḥ ha-Qodesh**, son
  **Shem**, sa **Kavod**, son **Davar**, sa **Ḥokhmah** quand elle parle
  (*Proverbes* 8), et de même sa **Ḥesed**, sa **Berit**, son **Lev**.
- ==Les noms divins gardent la leur== : **YHWH**, **ʾEl**, **ʾEl ʿElyon**,
  **ʾAdonai**… **ʾElohim** la prend quand il désigne Dieu ; les **ʾelohim** des
  nations restent en minuscule.
- ==Un lieu la garde== : le **Sheʾol**, *« parce que c'est un lieu, comme un
  pays »*.
- ==Tout le reste s'écrit en minuscule==, catégories d'êtres comprises :
  **nefilim**, **keruvim**, **refaʾim**, **kohen**, **tahor**, **ʿolah**,
  **ʾishshah**, **ʾish**, le **shem** d'un homme, la **kavod** du sol, la
  **ruaḥ** qui est le vent ou le souffle d'un vivant.
- ==Restent à part==, parce qu'ils fonctionnent comme des noms propres :
  **ʾAdam** (décision du 12 septembre 2026), et **Nistarot** quand il nomme le
  quatrième mode de la Kenesset.

==Ce que la règle demande, c'est de lire.== Seul le contexte dit si la
**ruaḥ** est le vent ou celle d'**ʾElohim** : la passe se fait emploi par
emploi, jamais par remplacement. Et quand le verset laisse les deux ouverts —
*Genèse* 8:1, où **ʾElohim** fait passer une **ruaḥ** sur l'**ʾeretz** —, le
français force un choix que l'hébreu ne fait pas : le §4.11 s'applique, et la
glose dit que la casse a été forcée.

**Les cas tranchés par l'auteur le 16 décembre 2026**, parmi ceux que la passe
avait laissés en attente :

- ==*Genèse* 2:7== — *« Majuscule à Gn 2:7 seulement »*. Au moment où **YHWH**
  **ʾElohim** la donne, c'est son souffle : **Neshamah**. Une fois donnée, c'est
  celle de l'homme : **neshamah** — à sa mort, dans *Toledot*, dans les fiches.
  La glose du verset dit que la majuscule est forcée.
- ==*Genèse* 8:1== — *« Minuscule, écho dans la glose »*. L'hébreu dit *ruaḥ*
  sans possessif : **ruaḥ**. La glose garde l'écho de *Genèse* 1:2 et dit que la
  casse est forcée.
- ==*benei ha-ʾelohim*== (*Genèse* 6:2, 4) — *« Fils d'ʾElohim partout »*, la
  lecture du vault verrouillé. Le français écrit « fils d'**ʾElohim** » ; la
  translittération ne change pas.
- ==La **Berit** d'**ʾElohim**== — *« Garder les 144 »* : les emplois montés
  d'après le contexte gardent leur majuscule.

**Ce qu'elle remplace.** Trois règles disaient le contraire : la majuscule des
« intraduisibles majeurs » (**Ruaḥ**, **Nefesh**, **Neshamah**), celle de
**Shem** après les déterminants, et celle des **nefilim** « d'une catégorie
d'êtres ». La majuscule y servait à dire ==l'importance== d'un mot. Elle ne dit
plus maintenant ==qu'une seule chose==.

**Appliquer dès la rédaction** — ne pas attendre une passe séparée.

**Tout mot translittéré s'ouvre — décision de l'auteur du 30 décembre 2026.**
Ses mots, devant un *ha-Māshīaḥ* resté en italique : *« tout ce que tu repères
dans mes fiches qui est directement écrit en translittération, aie le réflexe de
lui donner une fiche et de le rendre cliquable »*. Le lecteur qui rencontre un
mot hébreu ou grec au milieu d'une phrase française doit pouvoir le toucher.

*(Pas de liste ici : le pipeline lirait chaque tiret du §2.5 comme une entrée.)*

==Un mot== s'écrit `**mot**`, un nom de personne ou de lieu `[[clé|nom]]`.
Deux mots qui se suivent s'ouvrent chacun.

==Un mot sans fiche en reçoit une== (§2.5 ter), dans le même travail.

==Une forme que deux fiches revendiquent== nomme la sienne :
`**clé|mot**`. *Bənōth* est « les filles » ou « bâtir », et la phrase dit
laquelle : `**bat|bənōth**`. ==Pas encore dans le corpus publié== : la
branche `app-store`, qui bâtit l'app en vente, ne la lit pas.

==Un mot grec== ouvre le lexique grec par `**grec/psukhē|psukhē**`. Même
réserve : pas dans le corpus publié avant que la version de l'app qui l'ouvre
soit en vente.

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

- celui du §2.5 ==est devenu un lemme==. La puce d'un terme devient sa note de
  balisage dans `glossary.json`, et cette note est découpée en nœuds : le gras y
  ressort en nœud `term`, avec son propre `lemma`, et le rapport l'a signalé en
  lien mort ;
- celui du §3 ==n'a rien produit==. Le §2.5 a la préséance sur le §3 pour la
  définition (`reference.rs`), et le terme témoin avait déjà sa puce : sa case du
  §3 n'était pas lue.

Le §3 mord donc lui aussi, mais ==seulement pour les termes qui n'ont pas de
puce au §2.5== — ceux dont il fournit la définition. La prudence est de traiter
les deux, ce que la passe du 25 août avait fait.

**Pourquoi il fallait l'écrire.** Le document portait 337 gras d'insistance, et
==la phrase qui interdit le gras d'insistance en emploie trois==, dont un sur le
mot « accentuation », dans la clause même qui renvoie à `==…==`. Une règle que
son propre porteur viole à chaque page n'est pas violée : elle a ==un périmètre
que personne n'a écrit==. C'est exactement la forme du §2.9 — une pratique non
écrite ne se compare à rien, donc elle ne peut pas diverger visiblement. Elle est
écrite maintenant.

**Polices hébraïques — dossier `utilities/`.** Les polices pour composer le script hébreu (niveau 3) et le rendre dans Affinity Publisher vivent dans `utilities/` à la racine du dépôt : **SBL Hebrew** (`SBL_Hbrw.ttf`) et **Ezra SIL** (`EzraSIL2.51/`) — hébreu biblique avec voyelles et cantillation (*teʿamim*) ; **Taamey Frank CLM** (projet Culmus) — hébreu avec *teʿamim* ; **Frank Ruhl Libre** — hébreu moderne (fonte variable + statiques). **Attention aux licences** : Ezra SIL et Frank Ruhl Libre sont sous OFL, donc redistribuables — ce sont les deux que La Bible ONT embarque. SBL Hebrew relève d'un EULA propriétaire et Taamey Frank CLM d'une GPL dont l'exception ne couvre que les documents composés, pas un binaire : ces deux-là restent réservées à la composition Affinity et ne doivent jamais entrer dans une app ni dans un site. Ce sont les **assets typographiques** du projet, suivis dans le dépôt pour la composition — non distribués au lecteur (cf. principe de distribution : seuls l'intro et les chapitres du slot voyagent).

### 2.5 bis Marquage des accentuations — `==...==`

**Règle :** un mot qu'on veut mettre en relief **sans en faire un intraduisible** s'écrit `==mot==`.

C'est le surlignage natif d'Obsidian : il se voit en écrivant, et il n'était employé nulle part ailleurs dans le vault.

**Pourquoi cette troisième marque existe.** Le gras était détourné pour insister — `**« Jour »**`, `**Candidat intraduisible**`, `**Sarah**`. Or `**...**` veut dire « intraduisible », et rien d'autre. Le pipeline allait alors chercher une fiche de glossaire qui n'existait pas, et l'app affichait ces mots en or et touchables, promettant une explication qu'elle n'avait pas. L'intention était juste ; il lui manquait sa propre marque.

**Ce que chaque marque produit dans La Bible ONT :**

| écriture | rendu dans l'app | touchable |
|---|---|---|
| texte nu | encre | non |
| `==mot==` | **bordeaux clair `#862742`**, semi-gras | non |
| `[[Nom]]` | **terre brûlée `#603518`**, semi-gras — §2.10 | **oui** → fiche de **Shem** |
| `**mot**` | **ʾor**, semi-gras | **oui** → fiche de lexique |
| `*mot*` | italique | non |

**Quand employer `==...==` :**

- ~~tout nom propre~~ — **plus depuis le 29 août 2026** : les noms propres relèvent du §2.10, la couche des **Shemot**, et s'écrivent `[[Nom]]` ;
- un mot français que le texte nomme solennellement — `==« Jour »==`, `==« Nuit »==`, `==« Cieux »==` ;
- une métadonnée d'apparat critique — `==premier emploi dans l'ONT==`, `==Candidat intraduisible==`.

#### Les noms propres ont quitté cette marque — 29 août 2026

**Ils relèvent désormais du §2.10**, la couche des **Shemot**, et s'écrivent
`[[Nom]]` en terre brûlée. Ce qui suit est l'histoire de la règle, gardée parce
qu'elle explique pourquoi la couche existe.

Le 19 août, la règle avait été généralisée : de « un nom propre dont le verset
explique l'étymologie » à **tout nom propre, partout, à toutes ses
occurrences**. Le motif tenait : un lecteur qui arrive sans rien savoir ne
distingue pas Mitsrayim d'un mot ordinaire, et le §4.12 lui refuse la forme
française. Sans marque, le texte se lit comme une suite de mots opaques dont
rien ne dit lesquels sont des personnes et des lieux.

**Ce qui manquait, et que le 29 août a corrigé.** La couleur disait « ceci est
une personne, un lieu » — et s'arrêtait là. Le lecteur voyait qu'il y avait
quelque chose, sans pouvoir l'atteindre. Or un **Shem** *porte* : ==Avraham==
est « père d'une multitude », ==Peleg== le partage. La marque signalait un sens
sans jamais le donner.

**Un seul nom lui échappe encore.** `Shem` est tantôt nom propre, tantôt
intraduisible — le fils de Noaḥ et l'acte d'existence. La casse ne les sépare
pas : c'est un arbitrage verset par verset, réservé à l'auteur.

`Adam` figurait ici et en sort le 12 septembre 2026. La question était mal
posée : ==il n'y avait pas deux mots à départager==, et le départage utile
n'était pas la casse mais ==l'article==, que l'hébreu écrit lui-même. Le §2.5
porte les trois formes.

**Un effet à connaître, qui vaut pour la couche des Shemot.** Sur un chapitre
patriarcal, « Avraham » paraît jusqu'à 186 fois : la page devient très colorée.
C'est un choix assumé — la lisibilité pour qui découvre passe avant la sobriété
de la page.

**Quand ne PAS l'employer :** pour un vrai terme hébreu. Celui-là mérite une entrée de glossaire (§2.5 / §3) et donc `**...**`. Le marquer `==...==` reviendrait à priver le lecteur de sa fiche.

**Côté Affinity :** `==...==` ne déclenche aucun style au copier-coller. Un style de caractère dédié reste à créer si l'édition imprimée doit distinguer ce niveau.


### 2.5 ter Les fiches de lexique — `lexique/<lemme>.md`

**Règle :** l'explication qu'un lecteur reçoit en touchant un mot d'or ne
s'écrit pas ici, mais dans `lexique/`, un fichier par terme, nommé par son
lemme — `lexique/ḥesed.md`.

**Pourquoi une seconde source.** Ce document est écrit *pour le traducteur* :
ses entrées consignent un arbitrage — pourquoi **ʾElohim** reste en hébreu, ce
que « grâce » raterait de **ḥesed**. Le lecteur du 21ᵉ siècle qui touche le mot
n'a pas cette question. Il en a une autre, à laquelle rien ne répondait : ce que
le mot voulait dire pour qui l'écrivait. La fiche d'**ʾElohim** tenait en deux
phrases, celle de **YHWH** était la plus courte des cent cinq.

Ce n'est pas une source de vérité dédoublée : **une seule source par *fait***.
Le §3 garde l'hébreu, les formes, le rendu fixé et la règle de balisage ;
`lexique/` ne porte que l'explication, et remplace la définition quand elle
existe.

**La forme : les titres intermédiaires sont permis depuis le 30 août 2026.** Le
titre `# Elohim` sert de repère dans Obsidian, le pipeline l'ignore ; les lignes
vides séparent les paragraphes. Une fiche peut porter des sous-titres `##`, des
listes, des citations et des filets — `BlocDeFiche.swift` les rend tous, et il
est partagé par la feuille d'un intraduisible et celle d'un **Shem**.

**Ce que la règle disait avant, et pourquoi elle a changé.** Elle imposait
« des paragraphes et rien d'autre », parce que la feuille ne rendait en effet
que les paragraphes et **laissait tomber le reste sans rien dire**. Le pipeline
jetait les titres avant même de les émettre : deux silences en série, et celui
qui écrivait la fiche ne pouvait pas savoir lequel des deux l'avait mangée.

Les deux sont réparés côté app. La contrainte tombe donc, et elle devait
tomber : une fiche porte trois mouvements — la racine dans les six ==ruachim==,
le porteur, les renvois —, et sans leurs titres ils arrivent collés en un seul
flot.

Ce qui ne change pas : une fiche faite de blocs de texte voyage par la mise à
jour réseau du corpus et atteint les apps **déjà installées**, sans compilation
ni revue Apple.

**Une fiche déclare les formes qui lui appartiennent.** Décision de l'auteur du
8 septembre 2026. Après le corps, une section ==Formes== liste les formes
fléchies que le corpus emploie et qui doivent mener ici.

    ## Formes
    wayomer · vayomru · amarti · vaʾomar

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

**Ce qu'est un numéro de Strong.** L'identifiant qu'une concordance de 1890 a
attribué à chaque mot du vocabulaire hébreu, araméen et grec de la Bible — un
par lemme, 1 à 8674 pour l'hébreu. Ton témoin le porte déjà : `sources/he-wlc/`
écrit `lem=1254 a` sous בָּרָא et `lem=430` sous אֱלֹהִים.

==Il dit quel mot c'est. Il ne dit pas ce qu'il veut dire.== Le sens reste au §3
et à la fiche ; le numéro n'est qu'une clé. L'abus classique — *« Strong dit que
ce mot signifie X »* — confond un index avec une autorité, et l'ONT ne l'emploie
jamais ainsi.

**Pourquoi la fiche, et non le §3.** Parce que le §3 est un glossaire
d'==arbitrages de traduction== : il porte les intraduisibles et les rendus
fixés, et il n'a aucune raison de grossir de huit cents entrées pour accueillir
le vocabulaire ordinaire du corpus. Mesuré le 11 septembre : ==133 fiches sur
357== ont une entrée de glossaire. Les 224 autres seraient restées hors
d'atteinte.

La fiche, elle, ==existe pour chaque mot qui en mérite une==, et elle sait ce
qui l'identifie. C'est le même raisonnement qui avait placé les Formes ici
plutôt qu'au §2.5.

**Ce que ça change, et c'est le point.** Sans le numéro, la liseuse doit
==deviner== quel mot du verset hébreu ouvre quelle fiche : elle ôte les voyelles
et compare les consonnes. Or ==deux mots peuvent avoir le même squelette==, et
une devinette fausse ne rend pas le mot inerte — elle le rend ==touchable vers
la mauvaise fiche==, ce que le paragraphe précédent interdit déjà pour la
morphologie.

    un squelette qui se trompe est silencieux
    un Strong qui se trompe est contredit par le témoin

**Le cas qui l'a montré, et il est du jour même.** Le même וַיִּקַּח — qof à
dagesh forte — s'écrit `vayiqaḥ` dans un fichier verrouillé et `wayiqqaḥ`
dans un brouillon. Une jointure par squelette ==ne verra jamais cette
divergence== : les voyelles ôtées, les deux donnent ויקח. Le Strong la voit,
avec une donnée que le témoin porte déjà.

**Quand le témoin ne porte pas le mot.** Décision de l'auteur du 16 septembre
2026. Certains intraduisibles de l'ONT sont ==du Second Temple ou rabbiniques== :
`**milah**`, `**tevilah**`, `**shaliaḥ**`. Le témoin porte leur racine et pas
leur nom — il a *mul*, *taval*, *shalaḥ*, et aucun des trois substantifs.

La Source le ==déclare== au lieu de se taire :

    ## Source

    — · טְבִילָה

    Le témoin porte le verbe — *taval* (2881) — et aucun nom.

    Racine : 2881 · *taval*.

Le tiret dit ==le mot n'a pas de numéro==, la racine dit ==d'où il vient==, et
la note dit ==pourquoi==. Trois choses vraies, et aucune fausse jointure : le
pipeline ne lit aucun numéro sur cette ligne, donc il n'en affirme aucun.

==L'absence cesse d'être un silence.== Sans cette forme, rien ne distingue « le
témoin ne l'a pas » de « personne n'a cherché », et c'est exactement l'écart que
le contrôle doit pouvoir voir.

**Le cas est plus rare qu'il n'y paraît, et je m'y suis trompé.** Trois mots que
j'avais rangés ici ==ont bel et bien leur numéro== :

    YHWH Elohim   3068 + 430   deux mots, deux numéros — un composé
    teshuvah      8666         8 emplois, tous au construit ou préfixés
    parashah      6575         2 emplois dans Esther, « l'exposé exact »

Ma recherche cherchait ==la forme absolue vocalisée==, que le témoin n'écrit pas
toujours : `תְּשׁוּבָה` n'y paraît jamais nue, mais `לִתְשׁוּבַת` porte le lemme
8666. ==Chercher une forme n'est pas chercher un mot.==

Et pour les deux derniers, le §2.5 ter tranche seul : ==le numéro dit quel mot
c'est, il ne dit pas ce qu'il veut dire==. *Esther* emploie `parashah` pour
l'exposé d'une somme et l'ONT pour la division du texte — ==même lemme, autre
emploi==, et le numéro identifie sans arbitrer.

**Avant de refuser une dérivation, la mesurer.** Décision de l'auteur du
16 septembre 2026, et c'est une règle de méthode plutôt qu'une convention
d'écriture.

Ce document interdit les devinettes, et à bon droit : le §2.5 ter pose qu'une
résolution fausse ==n'éteint pas le mot, elle l'envoie ailleurs sans le dire==.
Mais s'abstenir sans mesure est ==le même défaut par l'autre bout== — on affirme
sans chiffre dans un cas, on renonce sans chiffre dans l'autre.

==Le témoin fournit presque toujours l'échantillon de contrôle.== Pour savoir si
l'on peut ôter l'article d'un nom, il suffit de prendre ==tous les mots qu'il
écrit des deux façons==, de dériver l'un depuis l'autre comme si l'on ne savait
pas, et de compter. Mille quatre cent quatre-vingt-deux paires étaient
disponibles ; personne ne les avait regardées.

**Le protocole, et il faut les trois étapes :**

1. ==dériver sur les cas dont le témoin donne la réponse==, et compter ;
2. ==regarder ce qui reste faux==, et chercher sa cause dominante — pas la
   supposer. Deux hypothèses ont été formées puis réfutées avant la bonne ;
3. ==séparer l'erreur de la variation d'orthographe==. Un scribe note une
   voyelle par une lettre-support ou par un point seul, et les deux graphies
   sont le même mot. Sans cette distinction on mesure le manuscrit, pas la règle.

    ôter le point systématiquement            70,0 %
    garder le point sur ב ג ד כ פ ת          82,3 %   ← le plafond

**Aucun de ces chiffres n'est une certitude, et un audit indépendant l'a
établi le jour même.** Ils répondent à ==trois questions distinctes==, que la
mesure confondait :

    la forme dérivée égale-t-elle la forme nue LA PLUS FRÉQUENTE ?     82,3 %
    égale-t-elle UNE forme nue attestée ?                              89,5 %
    est-elle LA FORME DE CITATION ?                                    non mesuré

==C'est la troisième qui était posée==, et aucune mesure ne l'a approchée. Cent
six fois, la dérivation produit une forme que le témoin écrit bel et bien —
comptée fausse parce qu'elle n'était pas la majoritaire. Et sur ==soixante
clés la cible était ex æquo== : c'est l'ordre des livres qui tranchait, non la
langue.

==Une occurrence n'est pas une forme de citation.== Le dagesh initial d'un mot
dépend de ce qui le précède et des accents (Gesenius §21) ; le choisir comme
cible fait juger du contexte pour une propriété du lexique.

**Ce qu'il faut fixer avant de remesurer** : quelle forme est la cible, comment
traiter le kétiv/qeré, que faire des ex æquo, et ==dans quel ordre on lit les
fichiers==. Le dernier point n'est pas une précaution de style — mesuré le même
jour, un simple `sorted` sur la liste des fichiers déplace le résultat :

    glob.glob (ordre du disque)    1220 majoritaires · 1326 attestées
    sorted(glob.glob)              1218              · 1328

`Counter.most_common` départage les ex æquo par ordre de première rencontre.
==Un pourcentage qui bouge quand on trie un `glob` ne mesure pas ce qu'on croit.==

**Et les huit restent une recherche lexicographique**, pas un arbitrage qu'un
programme puisse rendre.

**Ce que les chiffres disaient — et il faut lire la clause ci-dessus avant.**
==82,3 % sur l'ensemble, 70,3 % sur les gentilés==, la population qui importait.
Un taux se calcule sur ==la bonne population== ; ici elle se trouve être la
moins bonne, et c'est le contraire de ce qu'on attendait.

==Un 98,1 % a été publié une heure, et il était faux.== La comparaison ôtait
==tous== les points-voyelles pour juger si deux graphies étaient le même mot :
`עָם` et `עַם` y passaient pour identiques alors que ce sont deux sons. Un
instrument trop indulgent ne rend pas un chiffre approximatif — il rend ==un
chiffre faux, et toujours dans le sens qui arrange==.

Le résidu honnête se répartit ainsi, et seule la troisième ligne est du bruit :

    82,3 %   exact au caractère près
     7,4 %   voyelle différente      l'écrit ne dit pas si elle a été allongée
     7,4 %   lettre-support seule    le scribe note la voyelle autrement
     2,9 %   autre forme             deux pluriels, deux lieux

**Et la limite est structurelle**, non un défaut de la règle. L'auteur l'a
nommée en rappelant que ==l'hébreu est d'abord une langue orale== : les
points-voyelles sont une notation tardive, posée sur un texte qui se
transmettait par la voix. Quand l'article allonge la voyelle d'un mot, ==l'écrit
garde le résultat et perd l'opération== — `הָעָם` et `הֶעָשׂוּי` portent le même
signe, l'un l'a reçu de l'article et l'autre l'avait déjà. Un lecteur qui savait
la langue entendait la différence ; la page ne la porte pas. Trois règles
phonétiques ont été essayées sur ce résidu : elles ont gagné ==trois cas sur
1482==.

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

**Le corps de la fiche a son titre, et ses paragraphes sont de vrais
paragraphes** — décisions de l'auteur du 17 décembre 2026, qui lit tout dans
l'app avec une vue très basse. Après la prononciation, le corps s'ouvre par un
titre `##` — `## Le shem` pour un nom, `## Ce que le mot dit` pour un mot, ou un
titre propre à la scène —, sans quoi le lecteur voit « Prononciation »
au-dessus de toute la fiche : cent onze fiches étaient dans ce cas. Une section
qui est une partie de la précédente prend `###`. Et les paragraphes sont *de
sens* : 2 à 5 phrases, 120 mots au plus ; une phrase reste seule quand elle est
voulue — une ligne en `==…==`, une chute, un pivot qui annonce la section.
Cela vaut partout où l'on lit : fiches, ḥuqqot, feuilles d'introduction.

**La fiche dit d'où elle le sait** — décision de l'auteur du 23 décembre 2026 :
citer nos sources *« ça appuie nos affirmations »*, et il veut des fiches de très
bonne qualité. Après le corps et avant les `## Formes`, une rubrique
`## D'où nous le savons` nomme les sources, une par puce. *(Pas `## Sources` : la
section `## Source` est celle du numéro de Strong.)*

- **Ce qui demande une source** : tout ce que le verset cité ne montre pas de
  lui-même — une langue voisine, l'histoire, l'archéologie, une coutume, une
  prononciation, une date, l'avis d'un savant. Le texte hébreu se cite par son
  verset, et un compte dit sur quoi il porte.
- **La forme** : l'auteur, le titre en italique, l'année, la page ou l'entrée, puis
  ==ce que cette source établit==. Le titre porte le lien quand il en existe un.
- **Une source se lit avant de se citer.** Jamais de mémoire, jamais d'après un
  résumé de moteur de recherche ; citée par un autre livre, elle le dit.
- **Un avis contraire se nomme aussi**, quand un ouvrage sérieux le tient.
- **Rien trouvé** : l'affirmation part, ou la fiche dit qu'on ne sait pas.

Les modèles sont `lexique/ruaḥ.md` et `lexique/prononciation.md`. Le jour de cette
décision, 155 fiches parlaient d'une langue voisine ou d'histoire, et deux
nommaient une source.

**Le critère : la fiche doit agir dans les six ruachim.** Ce n'est ni
l'exactitude ni la densité qui font une fiche — c'est qu'elle opère selon les
six capacités de *Ésaïe* 11:2-3, qui sont aussi bien la règle d'écriture que
l'objet du corpus.

| | ce que la fiche doit faire |
|---|---|
| **ḥokhmah** | **aboutir**. Elle est opératoire : de l'érudition qui ne produit pas de compréhension a raté son office. |
| **binah** | **séparer entre**. Trancher ce que le mot français confond — « sagesse » d'avec habileté, « crainte » d'avec posture. |
| **ʿetsah** | tenir un **dessein arrêté**. Une fiche va quelque part ; ce n'est pas un commentaire qui vagabonde. |
| **gevurah** | **mener jusqu'au bout**. Pas de demi-explication laissée au lecteur. |
| **daʿat** | **faire connaître du dedans** — la centrale. |
| **yirah** | **se tenir à son rang**. Ne pas inventer, ne pas dépasser ce que le texte porte. |

**La daʿat commande tout le reste.** Elle est le connaître par participation,
qui suppose d'être *à l'intérieur* de ce que l'on connaît — et c'est exactement
ce qu'une fiche doit produire : faire **voyager le lecteur à l'intérieur de
l'époque**, non lui décrire l'époque du dehors. Une fiche qui explique depuis
notre monde — « l'hébreu ne dit pas X mais Y » — le laisse spectateur : elle
donne de l'information, pas de la connaissance.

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

### 2.6 Les noms des livres bibliques

**Règle pour le texte ONT et les noms de fichiers :** Les noms des livres bibliques sont toujours donnés dans leur forme hébraïque translittérée. Ces noms sont intraduisibles : leur titre hébreu est le vrai titre, souvent issu du premier mot du livre. Cette règle vaut aussi pour les noms de fichiers (ex. `bereshit-1.md`, pas `genese-1.md`).

**Format des titres de section ONT :**
- Titre principal : `# Bereshit 1` — le nom hébreu translittéré est le vrai titre, suivi du numéro de section ONT
- Sous-titre : `*(Genèse / בְּרֵאשִׁית 1:1 — 2:3)*` — le nom français comme pont de navigation pour le lecteur occidental, suivi du script hébreu et de la référence de verset

**Format dans le corps du texte :** *Bereshit* — toujours la translittération.

**L'article défini s'écrit `ha-`, minuscule et lié.** *El ha-Qolossiyim*,
*Igeret ha-Ivrim*, *Gevurot ha-Neviʾim*, *Bereshit ha-Yohanan*, *Ruaḥ
ha-Qodesh*, *ha-satan*, *benei ha-adam*. Jamais `Ha` collé en majuscule, jamais
`ha` collé sans trait d'union.

**Pourquoi la règle est écrite ici plutôt que sue.** Elle ne l'était pas, et le
corpus a porté trois conventions à la fois jusqu'au 25 août 2026 : `ha-` partout
où l'ONT forge un nom, `Ha` collé pour les seules *Igerot* — la forme même de
*Maʿasim HaShlichim*, que le §2.6 cite pour la rejeter —, et `ha` collé pour les
conteneurs du Ḥurban. Personne ne l'avait vu parce que chaque liste était
cohérente avec elle-même.

L'article n'est pas une partie du nom : c'est un morphème qui s'y attache. Le
trait d'union le montre, la majuscule le déguise en syllabe. Et la minuscule
tient l'ordre de lecture : le regard trouve d'abord *Qolossiyim*, le nom, et non
un *HaQolossiyim* qui n'existe dans aucune langue.

**La règle vaut pour les identifiants aussi** — dossiers, fichiers, slugs :
`el-ha-qolossiyim`, `igeret-ha-ivrim`, `igerot-lifnei-ha-hurban`. Ce sont eux
que les URL du site et les positions de lecture porteront ; les aligner coûtait
un renommage tant que les livres étaient vides, et deviendra une rupture le jour
où ils seront écrits.

**Logique :** Le nom hébreu est le nom réel de la section. Le nom français (Genèse, Exode...) sert uniquement de repère pour que le lecteur occidental s'y retrouve dans sa Bible traditionnelle — il apparaît en sous-titre, jamais comme désignation principale.

**Où se corrige le nom d'un livre — depuis le 16 décembre 2026.** Le titre que
les apps et le site affichent, comme le nom court, se lit dans
**`corpus-order.md`** : la cellule `Livre`, partie en italique, sans le pont, et
la colonne `Court`, reliées au livre par le numéro `#` (pipeline, ONTBibleApp
#674). ==Un titre se corrige donc dans `corpus-order.md`==. Les tableaux
ci-dessous restent la source de **la forme qu'un renvoi doit reconnaître** dans
le texte (*Bereshit* 9:8, *Genèse* 9:25), et le repli du titre quand
`corpus-order.md` ne le donne pas. Une forme changée ici sans l'être là-bas ne
change rien à l'écran.

**Répertoire des noms hébraïques — Torah :**
| Nom français | Nom hébreu | Translittération | Hébreu |
|---|---|---|---|
| Genèse | *Bə-řéʾshīth* | Bə-řéʾshīth | בְּרֵאשִׁית |
| Exode | *Shəmōth* | Shəmōth | שְׁמוֹת |
| Lévitique | *Wa-yiqřāʾ* | Wa-yiqřāʾ | וַיִּקְרָא |
| Nombres | *Bə-midbař* | Bə-midbař | בְּמִדְבַּר |
| Deutéronome | *Dəvāřīm* | Dəvāřīm | דְּבָרִים |

**Répertoire des noms hébraïques — Neviʾim (Prophètes) :**
| Nom français | Translittération | Hébreu |
|---|---|---|
| Josué | *Yəhōshuaʿ* | יְהוֹשֻׁעַ |
| Juges | *Shofətīm* | שֹׁפְטִים |
| Samuel (1-2) | *ShəmūʾÉl* | שְׁמוּאֵל |
| Rois (1-2) | *Məlākhīm* | מְלָכִים |
| Ésaïe | *YəshaʿYāhū* | יְשַׁעְיָהוּ |
| Jérémie | *YiřməYāhū* | יִרְמְיָהוּ |
| Lamentations | *ʾÉkhāh* | אֵיכָה | Décision ONT : placé en Neviʾim après *Yirmeyahu* (lien fonctionnel et historique direct), et non dans les Ketouvim — le regroupement des Megillot est rabbinique post-70 CE, pas Second Temple |
| Ézéchiel | *YəḥèzqÉʾl* | יְחֶזְקֵאל |
| Osée | *Hōshéaʿ* | הוֹשֵׁעַ |
| Joël | *YōʾÉl* | יוֹאֵל |
| Amos | *ʿĀmōs* | עָמוֹס |
| Abdias | *ʿOvadYāh* | עֹבַדְיָה |
| Jonas | *Yōnāh* | יוֹנָה |
| Michée | *Mīkhāh* | מִיכָה |
| Nahoum | *Naḥūm* | נַחוּם |
| Habacuc | *Ḥăvaqqūq* | חֲבַקּוּק |
| Sophonie | *TsəfanYāh* | צְפַנְיָה |
| Aggée | *Ḥaggay* | חַגַּי |
| Zacharie | *ZəkhařYāh* | זְכַרְיָה |
| Malachie | *Malʾākhī* | מַלְאָכִי |

**Répertoire des noms hébraïques — Ketouvim (Écrits) :**
| Nom français | Translittération | Hébreu |
|---|---|---|
| Psaumes | *Təhillīm* | תְּהִלִּים |
| Proverbes | *Mishlé* | מִשְׁלֵי |
| Job | *ʾIyyōv* | אִיּוֹב |
| Cantique | *Shīř ha-Shīřīm* | שִׁיר הַשִּׁירִים |
| Ruth | *Řūth* | רוּת |
| Ecclésiaste | *Qohèlèth* | קֹהֶלֶת |
| Esther | *ʾÈstéř* | אֶסְתֵּר |
| Daniel | *DāniyyÉʾl* | דָּנִיֵּאל |
| Esdras | *ʿÈzřāʾ* | עֶזְרָא |
| Néhémie | *NəḥèmYāh* | נְחֶמְיָה |
| Chroniques (1-2) | *Divřé ha-Yāmīm* | דִּבְרֵי הַיָּמִים |
| Esdras-Néhémie | *ʿÈzřāʾ-NəḥèmYāh* | עֶזְרָא נְחֶמְיָה |
| Jubilés | *Yōvəlīm* | יוֹבְלִים |
| Hénoch | *Ḥănōkh* | חֲנוֹךְ |
| Testament de Lévi | *Tsawwāʾath Léwī* | צַוָּאַת לֵוִי |
| 2 Ezra | *Ḥăzōn ʿÈzřāʾ* | חֲזוֹן עֶזְרָא |
| Apocalypse de Baruch | *Ḥăzōn Bāřūkh* | חֲזוֹן בָּרוּךְ |

**Répertoire des noms — Besorot (Évangiles) :**
| Nom français | Translittération ONT | Hébreu | Notes |
|---|---|---|---|
| Marc | *Mařqūs* | מַרְקוּס | Première *besorah* rédigée — dans les *Eduyot*. Nom complet : *Yohanan Marqus* (יוֹחָנָן מַרְקוּס — *Gevurot* 12:12) |
| Matthieu | *MattithYāhū* | מַתִּתְיָהוּ | "don de YHWH" — dans les *Eduyot* |
| Luc | *Lūqās* | לוּקָס | Nom grec translittéré — dans les *Eduyot* |
| Jean | *Bə-řéʾshīth ha-Yōḥānān* | בְּרֵאשִׁית הַיּוֹחָנָן | *Bereshit* de Yohanan — *besorah* cosmique-inaugurale, écho de *Genèse* 1:1, séparée des *Eduyot* |

**Répertoire des noms — Gevurot ha-Neviʾim et Maḥazeh :**
| Nom français | Translittération ONT | Hébreu | Notes |
|---|---|---|---|
| Actes des apôtres | *Gəvūřōth ha-Nəvīʾīm* | גְּבוּרוֹת הַנְּבִיאִים | "les *gevurot* (actes de puissance) de **YHWH** à travers ses *neviʾim*" — de *gavar* (גָּבַר) : être puissant, l'emporter. **YHWH** sujet grammatical, *neviʾim* instrument. Jamais *Maʿasim HaShlichim* (importait la catégorie grecque *apostolos* comme agent autonome). |
| Apocalypse | *Maḥăzéh Yōḥānān* | מַחֲזֵה יוֹחָנָן | *maḥazeh* = vision intérieure — même terme qu'en *Genèse* 15:1 |

**Répertoire des noms — Igerot (Lettres) :**
| Nom français | Translittération ONT | Hébreu | Notes |
|---|---|---|---|
| Romains | *ʾÈl hā-Řōmiyyīm* | אֶל הָרוֹמִיִּים | Igerot de Shaul |
| 1 Corinthiens | *ʾÈl ha-Qōřīntiyyīm ʾĀlèf* | אֶל הַקּוֹרִינְתִּיִּים א׳ | Igerot de Shaul |
| 2 Corinthiens | *ʾÈl ha-Qōřīntiyyīm Béth* | אֶל הַקּוֹרִינְתִּיִּים ב׳ | Igerot de Shaul |
| Galates | *ʾÈl ha-Gālātiyyīm* | אֶל הַגָּלָטִיִּים | Igerot de Shaul |
| Éphésiens | *ʾÈl hā-ʾÈfèsiyyīm* | אֶל הָאֶפֶסִיִּים | Igerot de Shaul |
| Philippiens | *ʾÈl ha-Fīlīppiyyīm* | אֶל הַפִּילִיפִּיִּים | Igerot de Shaul |
| Colossiens | *ʾÈl ha-Qōlōssiyyīm* | אֶל הַקּוֹלוֹסִּיִּים | Igerot de Shaul |
| 1 Thessaloniciens | *ʾÈl ha-Tèssālōnīqiyyīm ʾĀlèf* | אֶל הַתֶּסָּלוֹנִיקִיִּים א׳ | Igerot de Shaul |
| 2 Thessaloniciens | *ʾÈl ha-Tèssālōnīqiyyīm Béth* | אֶל הַתֶּסָּלוֹנִיקִיִּים ב׳ | Igerot de Shaul |
| 1 Timothée | *ʾÈl Tīmōthiyyōs ʾĀlèf* | אֶל טִימוֹתִיּוֹס א׳ | Igerot de Shaul |
| 2 Timothée | *ʾÈl Tīmōthiyyōs Béth* | אֶל טִימוֹתִיּוֹס ב׳ | Igerot de Shaul |
| Tite | *ʾÈl Tītōs* | אֶל טִיטוֹס | Igerot de Shaul |
| Philémon | *ʾÈl Fīlémōn* | אֶל פִּילֵמוֹן | Igerot de Shaul |
| Hébreux | *ʾIggèřèth hā-ʿIvřīm* | אִגֶּרֶת הָעִבְרִים | Anonyme — ancrée dans *Vayiqra* |
| Jacques | *ʾIggèřèth Yaʿăqov* | אִגֶּרֶת יַעֲקֹב | *Yaʿaqov* (יַעֲקֹב) — "talon / il supplante" |
| 1 Pierre | *ʾIggèřèth Kéfāʾ ʾĀlèf* | אִגֶּרֶת כֵּיפָא א׳ | *Kefaʾ* (כֵּיפָא) — araméen : "roc" |
| 2 Pierre | *ʾIggèřèth Kéfāʾ Béth* | אִגֶּרֶת כֵּיפָא ב׳ | |
| 1 Jean | *ʾIggèřèth Yōḥānān ʾĀlèf* | אִגֶּרֶת יוֹחָנָן א׳ | *Yoḥanan* (יוֹחָנָן) |
| 2 Jean | *ʾIggèřèth Yōḥānān Béth* | אִגֶּרֶת יוֹחָנָן ב׳ | |
| 3 Jean | *ʾIggèřèth Yōḥānān Gīmèl* | אִגֶּרֶת יוֹחָנָן ג׳ | |
| Jude | *ʾIggèřèth Yəhūdāh* | אִגֶּרֶת יְהוּדָה | *Yehudah* (יְהוּדָה) — "celui qui est loué" |

**Une ligne par livre, même quand ils portent le même nom — 17 décembre 2026.**
Les cinq livres doubles ou triples (*Corinthiens*, *Thessaloniciens*, *Timothée*,
*Pierre*, *Jean*) tenaient chacun sur une ligne, « 1-2 Corinthiens ». Le pipeline
lit cette table pour reconnaître un renvoi, et il ==refuse de déduire== « 2
Corinthiens » de « 1-2 Corinthiens » : ce serait juger sur une forme que le vault
n'écrit pas. Aucun renvoi vers ces onze livres n'était donc touchable, nulle part.
Chaque livre a maintenant sa ligne, avec le rang que `corpus-order.md` lui donne
(*Alef*, *Bet*, *Gimel*). Relevé par la session iOS sur une fiche que Gloire
montrait, où seule « Jérémie 1:8 » s'ouvrait.

#### Le nom porte la numérotation — 10 septembre 2026

**Décision de l'auteur.** Deux systèmes de numérotation coexistent dans l'ONT, et
==c'est le nom du livre qui dit lequel on emploie== :

    Bereshit 9:8      le verset ⁸ de l'unité ONT n° 9
    Genèse 9:25       le verset 25 du chapitre 9 de la Genèse reçue

Ce sont ==le même verset==, et la forme double est permise — recommandée même,
quand les deux servent le lecteur :

    Bereshit 9:8 / Genèse 9:25

**Pourquoi le nom, et pas une marque.** Parce qu'il n'y a alors ==rien à
deviner==. Une notation qui repose sur le contexte se lit juste tant que le
lecteur connaît le contexte ; un nom se lit seul. La règle ne signale pas
l'exception, ==elle supprime le cas d'exception==.

**Ce n'est pas une invention : c'est déjà la pratique du projet**, partout où les
deux systèmes se croisent —

- le **sous-titre** d'une unité : `*(Genèse / בְּרֵאשִׁית 15:1-21)*` ;
- le **pied de page** qui annonce la suite : `*Bereshit 9 : Genèse 9:18-29* ;
- le **§12** de ce document : `**Bereshit 8** (Genèse 9:1-17)`.

Les seules occurrences de `Genèse C:V` du corpus étaient déjà exactement cette
forme. ==Il n'y avait que les gloses pour l'ignorer==, et c'est là que les deux
fautes sont nées.

**Le rôle du nom français ne change pas** — le §2.6 lui assigne d'être ==le pont
de navigation vers la Bible que le lecteur connaît==. Une référence en
numérotation reçue est exactement cet office : elle ne désigne pas une unité de
l'ONT, elle dit où retrouver le passage ailleurs.

**Le piège, nommé pour qu'il ne se reproduise pas.** ==Ne jamais écrire un nom
ONT devant un numéro biblique.== C'est ce qui a produit les deux seules
références fautives du corpus, et le mécanisme est instructif : elles ont été
écrites ==en comptant les exposants affichés sur la page== au lieu de lire le
renvoi du sous-titre. Le comptage était juste — c'est le système qui était le
mauvais.

Et il faut le dire parce que la phrase qui précédait cette section l'y invitait :
elle disait *« Format dans le corps du texte **et les renvois** : *Bereshit* 7:2
— toujours la translittération »*. Écrite pour les ==noms== de livres, elle se
lisait comme couvrant les ==renvois chiffrés==. ==Une règle juste sur son propre
objet peut en fabriquer une fausse sur le terrain voisin.==

**La règle a une limite, et elle est structurelle.** Quatre livres portent ==le
même nom dans les deux langues== : `Amos`, `Ruth`, `Esther`, `Daniel`. Pour
eux, le nom ne peut rien distinguer — `Daniel 7:1` est la même chaîne dans les
deux systèmes.

Vingt-six références du corpus les visent, et ==aucune n'est ambiguë
aujourd'hui== : ces quatre livres n'ont pas d'unité ONT écrite, donc pas de
numérotation propre à confondre.

Le jour où l'un d'eux sera traduit, il faudra ==une marque explicite== pour ses
renvois internes — la forme `Daniel 7, v.1` du §2.6, ou la forme double. C'est
écrit ici pour qu'on le sache ==avant== d'écrire le livre, et non après.

**Quand l'hébreu et les Bibles françaises ne numérotent pas pareil —
décision de l'auteur du 16 décembre 2026.** Dans une trentaine de chapitres,
les versets ne portent pas le même numéro dans le texte hébreu et dans les
Bibles françaises : *Genèse* 32:29 de l'hébreu est 32:28 chez Segond, *Osée*
2:18 est 2:16, *Joël* 3:1 est 2:28, *Malachie* 3:22 est 4:4. ==La numérotation
de l'hébreu vient d'abord, celle des Bibles françaises suit entre
parenthèses== :

    Genèse 32:29 (32:28)
    Osée 2:18 (2:16)

C'est la numérotation du témoin (`sources/he-wlc/`), donc celle où le lecteur
de l'app et du site retrouve le verset hébreu ; la parenthèse garde le pont
vers sa Bible. Quand les deux numérotations coïncident, une seule s'écrit.
`scripts/numerotation.py` relève les renvois qui n'écrivent qu'un numéro là où
il en faut deux ; il ne corrige pas, car seul le verset dit lequel est écrit.
Relevé en écrivant les fiches de noms des Lettres, où trois usages coexistaient.

**Une réserve, pour ne pas la découvrir trop tard.** Certains noms français
portent des catégories que l'ONT ==refuse explicitement== : « Apocalypse » est le
calque que le §1 rejette, « Actes des apôtres » réintroduit l'*apostolos* que le
§2.6 écarte au profit du **shaliaḥ**, « Jean » perd l'écho de *Bereshit* 1 qui
fait tout le nom de *Bereshit ha-Yohanan*.

La règle ne mord pas encore sur eux : ==ces livres ne sont pas écrits==, donc ils
n'ont aucune unité ONT, donc aucune ambiguïté n'est possible. Le jour où ils le
seront, il faudra trancher entre garder le nom hébreu seul, forger un français
acceptable, ou juger que le pont vaut ce prix.

### 2.7 La feuille d'introduction

Chaque livre s'ouvre par une **feuille d'introduction** qui porte, une fois en amont, tout le cadre (situation, question du livre, comment lire, motifs, plan) — au lieu de le répéter en gloses page après page. L'introduction est la voix du projet (dense) ; le corps garde la voix vécue et ses gloses restent légères. Sections types : **Titre & shem · Régime d'auteur · Thème · Date d'émergence · Date de consignation · Contexte historique · But · Comment lire · Vue d'ensemble · Caractéristiques particulières · Échos dans la Berit Hadashah · Plan · Repères.** Fichier `*-0-intro.md` à côté du livre. Inaugurée avec *Toledot Adam ve-Ḥawwah*.

**Chaque section est un titre `##`, et la feuille s'ouvre dans l'ordre de la
liste** — décision de l'auteur du 17 décembre 2026, qui voit très mal : un vrai
titre est rendu plus gros, l'œil s'y pose, et VoiceOver parcourt une page titre
par titre. Une étiquette en italique en tête de ligne n'est rien de tout cela.
*Titre*, *Régime d'auteur*, *Thème* et les *Dates* étaient des lignes
`*Étiquette* — texte` collées en un paragraphe ; elles sont devenues `## Titre`,
`## Régime d'auteur`, `## Thème`… Le *Régime d'auteur* se disait deux fois — une
phrase en tête, un développement après *Contexte historique* — : au sélecteur,
« Fondre en une section » : la phrase ouvre la section, le développement suit, à
la place que la liste lui donne. Une subdivision d'une section prend `###`.

### 2.8 Les use cases d'annotation

Opérationnalise §2.1 : chaque terme du glossaire reçoit **un** use case — une combinaison fixe des trois niveaux, appliquée mécaniquement.

| UC | Type | Niveau 3 (hébreu) |
|---|---|---|
| **UC0** | Noms divins — hébreu/gras, jamais traduits ; glose fondatrice une fois dans tout le corpus | généreux |
| **UC1** | Intraduisible — le mot reste hébreu (gras) | 1re occ. |
| **UC2** | Noyau *(traduit, hébreu persistant)* — *tselem*/représentant fonctionnel, *demut*/modelé sur, *moʿed*/temps fixé, *minḥah*/tribut… *(Cette case donnait *shamayim*, *eretz* et *adamah* pour exemples ; les trois sont passés en UC1 le 12 septembre 2026. La catégorie garde son office — ==un mot traduit dont l'hébreu revient assez souvent pour que le lecteur l'apprenne== — et change d'illustration.)* | **≥ 1×/chapitre** (régime b) |
| **UC3** | Traduit standard *(le défaut)* — *tselem*/représentant fonctionnel, *banah*/édifia… | 1re occ., puis nu |
| **UC4** | Nom propre | 1re occ. + identification sur 5 occ. (§4.12) |
| **UC5** | Glose seule — structure (mérisme, chiasme, ambiguïté, silence) | — |
| **UC6** | Français simple — mot ordinaire hors glossaire | — |

Règle : le gras **est** la translittération exacte (apostrophes comprises : **Sheʾol**, **malʾakh**), jamais une francisation.


### 2.9 Comment s'écrit une translittération

Les sections précédentes disent **où** placer une translittération et **comment
la baliser**. Aucune ne disait **comment l'écrire** — et le corpus l'écrivait
pourtant d'une seule façon depuis le début, sans que rien ne la fixe.

**Pourquoi l'écrire maintenant.** C'est l'état exact où se trouvait la règle de
l'article avant le 25 août 2026 : le vault portait alors trois conventions à la
fois, et personne ne l'avait vu *parce que chaque liste était cohérente avec
elle-même*. Une pratique non écrite ne se compare à rien ; elle ne peut donc pas
diverger visiblement. Ce qui suit ne change aucune ligne du corpus — c'est le
relevé de ce qu'il fait déjà, rendu opposable.

#### La réforme du 21 décembre 2026 — les voyelles, le resh et le tav

**Décisions de l'auteur du 21 décembre 2026**, d'abord dans une note
(« Update 1 »), puis au sélecteur. Il apprend à lire l'hébreu depuis le
18 décembre, et il a vu que la translittération ne disait pas ce que les points
écrivent. Ces règles ==remplacent== celles du 16 décembre sur les mêmes points ;
le reste de la réforme du 16 tient.

| | rendu | exemples |
|---|---|---|
| **ר** *resh* | ==`ř`==, le *r* roulé, qui n'est pas le *r* français | *řūaḥ*, *bāřāʾ* |
| **תּ** *tav* avec dagesh | `t` | *tōřāh* |
| **ת** *tav* sans dagesh | ==`th`== | *bə-řéʾshīth*, *bəřīth* |
| **ָ** *qamets* | `ā` ; qamets bref : `o` | *shāmayim*, *ḥokhmāh* |
| **ַ** *patah*, **ִ** *hiriq*, **ֻ** *qibbuts* | `a`, `i`, `u` nus | *mayim*, *yiqqāwū* |
| **ִי** hiriq + yod, **וּ** shuruq, **וֹ** holam + vav | `ī`, `ū`, `ō` | *ʾĔlohīm*, *tōv* |
| **ֹ** *holam* sans vav | `o` nu — la barre suit ce qui est écrit | *ʾĔlohīm*, *ḥoshèkh* |
| **ֵ** *tsere*, **ֶ** *segol* | `é`, `è` | *pəné*, *ʿèřèv* |
| **ֲ ֱ ֳ** *hatef* | `ă`, `ĕ`, `ŏ` | *ʾĔlohīm* |
| **ְ** *shva* | `ə` quand il se prononce, rien quand il est muet | *bə-*, *wa-yəhī*, *malʾākh* |

**Les mots d'or et les noms suivent**, et leurs fiches sont renommées ; les
anciennes clés redirigent, et la recherche replie `ř` sur `r` et ôte les
marques : taper *ruah* trouve *Řūaḥ*.

**L'alef muet s'écrit, à sa place : après la voyelle qui le précède.** Rappelé par
l'auteur le 21 décembre 2026 : דָּנִיֵּאל s'écrit *DāniyyÉʾl*, בְּרֵאשִׁית *bə-řéʾshīth*, רֹאשׁ *řoʾsh*, בָּרָא *bāřāʾ*. Quand
l'alef porte lui-même une voyelle, il s'écrit avant elle, et il s'entend : מִיכָאֵל
*MīkhāʾÉl*, שְׁאַלְתִּיאֵל *ShəʾaltīʾÉl*. ==La place du demi-anneau dit donc si l'alef
se prononce== : *-yéʾl* est muet, *-āʾél* ne l'est pas.

**Le shva après une voyelle longue se prononce d'ordinaire, pas toujours.** Il est
muet quand il ferme la syllabe : שֵׁשְׁבַּצַּר (*Esdras* 1:8) porte un tsere puis un
shva, et le ב qui suit garde son point, ce qui prouve que rien ne se prononce
entre les deux. Quand aucune lettre de ב ג ד כ פ ת ne suit, l'écrit ne le dit
pas : le générateur le signale, et on tranche.

**La translittération suit ce que le verset porte.** תֹהוּ en *Genèse* 1:2 s'écrit
*thohū* : le ת y a perdu son point, parce que le mot d'avant finit par une
voyelle. Le même mot s'écrit *tōhū* là où le point est écrit.

**Elle se produit depuis les points, elle ne se recopie pas.**
`scripts/translitterer.py` lit chaque mot hébreu avec ses points, et le témoin
accentué (`sources/he-wlc`) pour l'accent, le qamets bref, le shva prononcé et
les préfixes. Il a d'abord été éprouvé sur *Be-reʾshit* 1 (201 mots). Le holam
derrière `HOLAM_SELON_ECRIT` : une ligne suffit pour passer à la règle des
grammaires (*ō* même sans vav), si l'auteur la choisit plus tard.

**Le texte hébreu entier a la sienne, mot par mot** : les 39 livres du témoin,
dans `sources/translitterations/he-wlc/<Livre>.json`, écrits par
`scripts/translitterer-les-sources.py`, une entrée par mot, dans l'ordre du
témoin. Elle sert la feuille « Verset d'origine » de l'app. ==Elle ne se corrige
pas à la main== : on ajoute le cas à `scripts/eprouver-la-translitteration.py`, on
corrige le générateur, on relance ; la CI refuse une table périmée ou un cas
perdu. Un mot que le témoin écrit sans points reste vide. La minuscule des dieux
des nations se lit emploi par emploi dans `scripts/foreign-gods.json`.
Contrôlée le 23 décembre 2026 contre la transcription de l'ETCBC, consultée et
non redistribuée : les lectures fausses ont été corrigées dans le générateur
(*Yəřūshālayim*, *shāmmāh*, *wa-yāmoth*, *ʾăkholkhā*…).

**Appliquée à tout le corpus le 23 décembre 2026**, sur une demande de l'auteur
(« fais tout ») : niveaux 3, gloses, mots d'or, noms, titres des livres, fiches.

**Les clés ne changent pas.** Le nom d'un fichier de `lexique/`, un dossier et les
entrées du §2.5 et du §3 de ce document gardent leur graphie d'avant : `berit`,
`ruaḥ`, `Avraham`. Ce sont des clés, et les surlignages des lecteurs y tiennent. Le
pipeline les rejoint seul : il lit `**bəřīth**` et ouvre `berit`. ==Dans un texte
qu'on écrit, on emploie donc la graphie nouvelle== — celle du titre `# …` de la
fiche —, et `[[Clé|Nom]]` pour un nom dont les lettres ont bougé :
`[[Koush|Kūsh]]`. Une forme que le pipeline ne rejoint pas se déclare dans les
`## Formes` de la fiche.

**Restent dans leur graphie** : les noms sans témoin hébreu pointé (*Mahaway*,
*Shemiḥazah*, *gibbarayaʾ*, les idoles du *Ḥăzōn ʾAvřāhām*), les récits datés de
ce document et les journaux, qui citent les formes de leur temps.

#### La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus

**Décisions de l'auteur, réunies le 16 décembre 2026** pour régler d'un seul
tenant ce qui traînait. Trois avaient été prises ==le 4 décembre== — le het en
`ḥ`, le vav en `w`, le bet spirant en `ḇ` (devenu `v` l'après-midi du 16, règle 2) — et appliquées en partie dans une
passe restée en attente (#148) ; il les a confirmées le 16. Il y a ajouté ce
jour-là les demi-anneaux partout, muets compris, le trait d'union aux préfixes,
les noms des livres, et les identifiants en ASCII. Une seule graphie pour tout
ce que le projet écrit.

Cinq règles. Elles ==remplacent== ce que les sections suivantes disent sur les
mêmes points ; ces sections restent écrites, comme l'histoire des décisions
qu'elles portaient.

| | avant | désormais | exemples |
|---|---|---|---|
| **ח** *het* | `ch` | ==`ḥ`== | Noaḥ, **ḥesed**, **ruaḥ**, Ḥanokh |
| **ו** *vav* consonne | `v` | ==`w`==, `ww` s'il est géminé | Dawid, Ḥawwah, *wa-yehi*, *tiqwah* |
| **ב** *bet* sans dagesh | `v` | ==`v`==, et `b` avec dagesh | ʾAvraham, **davar**, **tov**, **lev** |
| **א** **ע** alef, ayin | marqués à peu près | ==partout==, muets compris | *reʾshit*, *roʾsh*, *loʾ*, Yeḥezqeʾl |
| préfixes inséparables | collés | ==trait d'union== | *ha-shamayim*, *be-reʾshit*, *wa-yoʾmer*, *le-ʿolam* |

**1. Le het se rend `ḥ`.** Le `ch` avait été choisi pour séparer le het du khaf
(`kh`), et il le faisait. Mais l'œil français lit `ch` comme « chat », et le
§2.12 devait le combattre à chaque fiche. Le point souscrit dit exactement ce
qu'il faut : ==un *h* qui n'en est pas un==. Avec lui, `ch` sort du système ; le
khaf garde `kh`. Le pipeline protège déjà `ḥ` dans ses clés (`LETTRES_SAVANTES`).

**2. Le vav consonne se rend `w`, et le bet sans dagesh `v`.** `v` rendait
==deux lettres==, le bet sans dagesh et le vav : la collision exacte que ce
tableau refuse pour `ch`/`kh` et `k`/`q`. Le vav prend donc `w` partout où il est consonne : la conjonction et le
vav consécutif (*we-*, *wa-*), le milieu d'un mot (*Dawid*, *tiqwah*), le nom de
la lettre (*waw*). Géminé, il s'écrit `ww` (*Ḥawwah*, *shiwwiti*). Quand il porte
une voyelle, il reste voyelle : `o` (holam), `u` (shuruq, et la conjonction *u-*).
Le bet sans dagesh s'écrit ==`v`==, et le bet avec dagesh garde `b`.
C'est la décision de l'auteur du 16 décembre 2026, l'après-midi : elle revient
sur le `ḇ` (U+1E07) décidé le 4 et appliqué le matin même. Le motif est la
prononciation : l'hébreu tel qu'on le lit aujourd'hui dit [v], comme la
tradition tibérienne dont viennent les points du témoin (§2.12, KB-0074). Le
`ḇ` voulait que ==la lettre se voie== (*« je veux pouvoir le lire et le
savoir »*, 4 décembre) ; c'est désormais l'hébreu écrit à côté qui la montre,
et la note `lexique/prononciation.md` pour qui veut bien prononcer. ==Aucune
confusion n'en revient== : le vav s'écrit `w`, donc un `v` de la
translittération est toujours un bet. Les 3 314 `ḇ` du vault et les 63 fiches
dont le nom en portait un ont été convertis le même jour, par
`scripts/convert-bet-to-v.py`, et les anciennes clés redirigent.

**3. L'alef et l'ayin se marquent partout, muets compris.** C'est la règle du
9 septembre prise entière : à l'initiale, au milieu, en finale, et que la lettre
s'entende ou non. La question est ==quelle lettre est là==, non ce qu'on entend.
Le vault marquait l'alef muet une fois sur deux (*vayarʾ* oui, *reshit* non) ; ce
n'est plus un choix au cas par cas. L'ayin s'entend (§2.12) et distingue des mots
— *ʿed* le témoin, *ʾed* la vapeur de *Bereshit* 2:6 ; l'alef ne s'entend
presque pas en tête, mais il dit quelle lettre est là.

==*Yeshuaʿ* suit la règle==, décision de l'auteur du 16 décembre 2026, le
soir : *« Yeshuaʿ partout »*. יֵשׁוּעַ finit par un ayin, comme *Yehoshuaʿ*, dont
il est la forme courte. Le grec, qui n'a pas de gutturale, l'a perdu
(*Iēsous*), et le vault écrivait encore *Yeshua* : dix emplois dans le vault
public, et plus de cinq cents dans l'atelier.

**4. Les préfixes inséparables prennent un trait d'union** : *be-*/*ba-*, *ke-*/*ka-*, *le-*/*la-*, *mi-*/*me-*, *we-*/*wa-*/*u-*,
*ha-*, *she-*, devant un mot qu'on trouve seul au dictionnaire — *ha-shamayim*,
*be-reʾshit*, *wa-yoʾmer*, *mi-pi*, *u-khe-ʿetsem*. Trois précisions :

- ==une préposition qui porte un suffixe reste d'un bloc== — *lakhem*, *bo*,
  *mimmenni* — et de même ==une préposition composée que le dictionnaire donne
  comme une entrée== — *lifnei*, *lefanai*, *mipnei* ;
- l'article absorbé par une préposition donne ==un seul préfixe== : *ba-*, *la-*,
  *ka-* (*ba-shamayim*) ;
- le redoublement que l'article produit ==ne s'écrit pas== (*ha-shamayim*, non
  *hash-shamayim*), selon la règle du 12 septembre ; et le maqqef se rend par un
  trait d'union, comme avant (*ʿad-ʿolam*, *ʾet-ha-ʾadamah*).

**5. Les noms des livres suivent, et les identifiants avec eux — en ASCII.**
Les titres prennent la graphie entière : *Be-reʾshit*, *Wa-yiqraʾ*,
*Be-midbar*, *Shir ha-Shirim*, *Divrei ha-Yamim*, *Yeḥezqeʾl*, *Ḥazon
ʾAvraham*. Le pont français reste sous chaque titre.

Les identifiants suivent aussi, mais ==sans lettre savante==. C'est la règle de
l'auteur du 3 décembre 2026 — *« Quand il s'agit de documents, de noms de
fichiers etc, mets juste h simple »* —, confirmée le 16 décembre :

    le TEXTE que le lecteur lit       ḥ ʾ ʿ             Ḥazon ʾAvraham
    le NOM d'une fiche                ḥ ʾ ʿ             ḥesed, davar, roʾeh — c'est une clé
    dossiers, fichiers, adresses,     h, v, w, trait    hazon-avraham, be-reshit,
    identifiants de livres et clés    d'union, sans ʾ ʿ  wa-yiqra

Un `ḥ` dans un chemin se décompose différemment sur APFS (NFD) et sous Linux
(NFC), s'encode en `%E1%B8%A5` dans une adresse, et doit être échappé dans
chaque script. ==La lettre savante sert l'œil du lecteur ; un chemin sert la
machine.== Le nom d'une fiche fait exception parce qu'il ==est== sa clé : une
fiche nommée `hesed` ne serait jamais trouvée par le mot d'or `ḥesed`.

Renommer les identifiants coûte ==une migration== : ils entrent dans les
surlignages, les positions de lecture et les données synchronisées. Elle est
la dernière étape du chantier.

**Ce que la réforme ne touche pas.** L'écriture hébraïque. Les témoins de
`sources/`. Les archives des paroles de l'auteur — `sessions/`,
`restranscriptions/`. Et les journaux, qui citent les formes de leur temps : une
entrée du 8 septembre qui écrit `Chanokh` dit ce qui était vrai ce jour-là.

**Comment elle s'applique.** En cinq étapes, chacune sa pull request, mesurée
avec le vrai pipeline ; le plan est dans `context/chantier-de-la-graphie.md`.
==Aucune forme n'est devinée== : chaque `v` et chaque `ch` est confronté à la
lettre hébraïque qu'il rend, et ce qui ne s'aligne pas est relu, non converti.

#### Les consonnes

| lettre | rendu | exemples du corpus |
|---|---|---|
| **ח** *het* | `ḥ` | **ḥesed**, **ḥokhmah**, **ḥattat**, *ḥoshekh*, *ḥayah* |
| **כ** *kaf* (avec dagesh) | `k` | *kavod*, *kohen*, *kavash* |
| **כ / ךְ** *khaf* (sans dagesh) | `kh` | cho**kh**mah, choshe**kh**, mela**kh**ah, Chano**kh** |
| **ק** *qof* | `q` | *qadosh*, *qodesh*, *qara*, *qanah* |
| **ט** *tet* | `t` | **tov**, **tevilah** |
| **ת** *tav* | `t` | *tohu*, *tehom*, **teshuvah** |
| **צ** *tsade* | `ts` | *tselem*, **tsedeq** |
| **שׁ** *shin* | `sh` | *shamayim*, **Shem**, **shaliaḥ** |
| **ו** *vav* | `w` | *wayomer*, *Ḥawwah*, *Yawan*, *ʿanawim* |
| **ב** *bet* (avec dagesh) | `b` | *Bavel*, *boqer*, *baraʾ* |
| **ב** *bet* (sans dagesh) | `v` | **davar**, **kavod**, **tov**, **naviʾ** |

Deux distinctions portent tout le système, et il faut les tenir :

- `ḥ` et `kh` ne sont **pas** deux graphies du même son — ils rendent deux
  lettres différentes, ==le het et le khaf==. Écrire « khata » pour חָטָא mettrait
  à la place du het le signe réservé au khaf ;
- `k` et `q` séparent de même le ==kaf== du ==qof==, ce qui garde *kohen* (כֹּהֵן)
  distinct de *qodesh* (קֹדֶשׁ).

**Le pe spirant se rend `f`, jamais `ph`.** Décision de l'auteur du 8 septembre
2026 — ==et c'est la même règle que celle du tet et du tav ci-dessous==.

Le principe que le tableau applique n'est pas « rendre la lettre » : c'est
==distinguer ce qui se percuterait==. `ḥ` et `kh` séparent le het du khaf ;
`k` et `q` séparent le kaf du qof. Le pe spirant, lui, ==n'entre en collision
avec rien== : aucune autre lettre hébraïque ne donne `f`.

`ph` paierait donc le coût d'un digramme ==sans rien acheter==. Et le coût est
réel : `שָׂפָה` s'écrirait `saphah`, où l'on ne saurait plus si c'est un pe
spirant suivi de `ah` ou un `p` suivi de `hah`. Le corpus porte quatre mots où
un pe est suivi d'un he.

*(Le digramme `kh` a exactement le même défaut — onze cas, dont* berakhah *—
et il est gardé parce qu'il ==achète une distinction==. C'est la comparaison
qui tranche, non l'ambiguïté prise seule.)*

**Huit mots divergeaient**, et c'est ce qui a rendu la règle nécessaire :
`Yafet`/`Yaphet`, `Ofir`/`Ophir`, `alef`/`aleph`, `Yosef`/`Yoseph`,
`shafat`/`shaphat`, `raḥaf`/`rachaph`, `haʾaf`/`haaph`. ==Le même mot écrit des
deux façons==, ce qui n'est plus une convention lexicalisée mais la forme exacte
que le §2.9 existe pour fermer.

**227 occurrences converties**, et trois fiches renommées — `Yaphet` → `Yafet`
(105), `shiphchah` → `shifḥah` (46), `Nephilim` → `Nefilim` (33).

==Le balayage a été fait par liste blanche, et il fallait.== Un filtre qui
excluait le français aurait converti *Pharaon*, *téléphone*, *Euphrate*,
*Philistins*, *orphelin*, *Josèphe*, *Memphis*, *alphabet*. On énumère les
formes hébraïques ; on ne soustrait pas les autres.

Et ==les noms de binyanim ne bougent pas== — *Hiphil*, *Niphal*, *Hophal*
relèvent de la nomenclature grammaticale internationale, non du vocabulaire du
corpus.

En revanche `t` rend indifféremment le **tet** et le **tav** : la distinction
existe en hébreu, l'ONT ne la porte pas, et l'hébreu de niveau 3 la rétablit
pour qui la cherche.

**Le tav se rend `t`, partout, finale comprise** — décision de l'auteur du
16 décembre 2026, le soir, au sélecteur : « t partout ». Le vault écrivait
encore **berith** et *Ruth* avec un `h` qui ne rendait aucune lettre hébraïque,
alors qu'il écrivait déjà *Berit Hadashah* sans lui. Ce sont désormais
**berit** (la fiche, ses formes comme **berit-ʿolam**, et la redirection de
l'ancienne clé), *Rut* et *ʾEster* ; les ponts français « Ruth » et « Esther »
restent sous les titres.

**Une translittération ne porte jamais de tréma** — décision de l'auteur du
16 décembre 2026, la nuit : *« ʾEl Roʾi corrige, pas d'exception »*. Le tréma
est un signe du français : dans *Metoushaʾel* ou *Layish*, il disait qu'on ne lit
pas une diphtongue. Le système en a d'autres pour le dire : `ʾ` marque l'alef
(*Metoushaʾel*, *ʾEl Roʾi*), `y` marque le yod (*Layish*). Avec les deux, la
lettre était marquée deux fois. Selon l'auteur, un tréma signale souvent un mot
écrit avant qu'il en sache la graphie. ==Les mots français gardent le leur== —
*hébraïque*, *ambiguïté* —, comme les ponts (« Ésaïe », « Joël ») et les titres
d'œuvres (*Apocalypse de Moïse*). Là où retirer le tréma laissait une forme
française, le nom a pris sa forme hébraïque (§4.12) : *Yisraʾel*, *Mosheh*,
*Sinai*, *Yishmaʿeʾl*.

#### L'alef et le ayin se marquent partout — 9 septembre 2026

**Décision de l'auteur.** L'ONT adopte ==la convention savante== : l'alef prend
son demi-anneau `ʾ` et le ayin le sien `ʿ`, ==à l'initiale, au milieu et en
finale==, sans exception de position.

    ʾElohim     אֱלֹהִים        ʿolam      עוֹלָם
    naviʾ       נָבִיא          zeraʿ      זֶרַע
    ʾish        אִישׁ           ʿirin      עִירִין
    baraʾ       בָּרָא          ḥataʾ     חָטָא

==Ce que cette décision remplace, et pourquoi il faut le garder écrit.== Le
matin même, ce document posait l'inverse sur deux points : l'alef finale ne se
notait pas ==parce qu'elle est quiescente==, et rien ne se notait à l'initiale
==parce qu'il n'y a là aucune syllabe à couper==. Le second argument avait servi
à retirer sa marque à `**irin**`, et l'auteur l'avait demandé ==explicitement
linguistique==.

Les deux raisonnements étaient justes ==sur leur propre question==, qui était :
*qu'est-ce qui s'entend ?* La convention savante répond à une autre question :
*quelle lettre est là ?* Elle note ==le squelette consonantique==, et une lettre
muette est une lettre.

==On ne prend pas la moitié d'un système== — ce document le disait déjà en
écartant le demi-anneau savant pour le seul ayin initial. Le prendre entier, ou
pas du tout. Il est pris entier.

==Ce que ça n'a pas changé.== Le `t` rend toujours indifféremment le **tet** et
le **tav** : la convention savante les distingue par des points souscrits, que
l'ONT n'emploie pas. ==La décision porte sur les demi-anneaux, non sur les
diacritiques en général.==

==La passe.== ==2339 marques== — 635 sur les niveaux 3, 1704 sur les termes en
gras et les liens de **Shemot** —, et ==59 fiches renommées==. Différentiel
vérifié : 628 marques sans fiche avant, 628 après, ==aucun lien cassé==. Le slug
du pipeline retire les demi-anneaux sans séparateur, donc `naviʾ` et `navi`
retombent au même endroit.

==Le danger était `El`==, et il valait d'être vu. Le mot vit dans `**ʾEl
ʿElyon**`, dans `Bet-El`, et dans les **Shemot** théophores — `Mikhaʾel`,
`Yishmaʿel`, `Rafaʾel`. Un remplacement au motif les aurait tous détruits. Les
délimiteurs de gras et de lien l'ont évité : `**El**` et `[[ʾEl]]` ne matchent
que le mot seul. ==C'est la troisième fois de la journée qu'une liste blanche
sauve une passe== — après le pe et l'alef préfixée.

==Et un contrôle a servi en passant.== La règle du §3.2 sur le possessif —
*toujours ta/sa/ma **ʾishah**, jamais ton/son/mon* — était violée une fois. Le
glossaire la signale comme « erreur récurrente à ne jamais reproduire » ; elle
l'était en effet.

#### Le he final se rend `h` — sauf quand il est directionnel

**Décision de l'auteur du 8 septembre 2026.** Le ה final se translittère `h` :
*Ḥawwah*, *Sarah*, *Amorah*, *Yonah*, *Mikhah*, *Nehemyah*.

**Ce he ne se prononce pas, et la règle tient quand même.** C'est le point que
l'auteur a soulevé le jour même, et il faut l'inscrire ici parce que la section
voisine dit le contraire ==pour une autre lettre==.

Le ה final est ==une mater lectionis== : une lettre-support, qui porte la
voyelle sans ajouter de son. *Sarah* se dit *sa-RA*, *emunah* *e-mou-NA*,
*Mosheh* *mo-SHÉ*. Le `h` y note ==la lettre==, non ==le son==.

Les deux décisions du 8 septembre reposent donc sur ==deux principes
distincts==, et les confondre conduirait à défaire l'une par l'autre :

| décision | ce qui la fonde |
|---|---|
| ayin final → `ʿ` | la ==phonétique== — il s'entend, avec patach furtif |
| he final → `h` | la ==graphie== — deux lettres qu'une seule écriture confondrait |

==La phrase « une lettre qui se prononce se translittère » ne vaut que pour le
ayin.== Appliquée au he, elle conduirait à ==retirer== le `h` final — l'inverse
de ce qui est décidé ici. Elle est écrite deux sections plus haut, et elle y est
juste ; elle ne s'étend pas.

**Le cas qui l'a éprouvée est le plus visible du corpus.** מֹשֶׁה finit par un
he : la règle donne donc `Mosheh`, appliqué le jour même, ==30 occurrences==.
`Moshe` aurait été une exception tacite sur le nom le plus reconnaissable —
c'est-à-dire exactement la forme de défaut que le §2.9 existe pour fermer. Une
exception peut se décider ; elle ne peut pas ==rester muette==.

Le corpus le faisait ==à 22 contre 14==, sans que rien ne le fixe — et les
quatorze divergences ne se voyaient pas, chaque nom étant cohérent avec lui-même.
C'est la forme que le §2.9 existe pour fermer, rencontrée une fois de plus sur
son propre terrain.

**Le cas qui tranche est une collision.** אֱלִישָׁ**ה**, fils de [[Yawan]] en
*Bereshit* 10, finit par un ==he==. אֱלִישָׁ**ע**, le **naviʾ**, finit par un
==ayin==. Deux lettres, deux noms, deux personnes. Les rendre tous deux par
`Elisha` ferait porter une seule graphie à deux **Shemot** distincts — ce que le
tableau des consonnes refuse déjà pour `ḥ`/`kh` et `k`/`q`.

**L'exception : le he directionnel.** סְפָרָה, en *Genèse* 10:30, n'est pas un
nom finissant par he — c'est *Sefar* ==plus le ה locatif==, celui qui dit « vers ».
Le même qui donne *Mitsraymah*, « vers Mitsrayim », et *hapetḥah*, « vers
l'entrée ». ==Le ה n'appartient pas au nom==, il marque un mouvement.

On translittère alors le syntagme entier — `Sefarah` rend bien סְפָרָה —, mais
==la fiche garde le nom nu==, `Sefar`, parce que c'est lui le **Shem**.

**Cette exception a été trouvée en la ratant.** La passe avait produit `Sefarh`,
qui n'est ni le nom ni le syntagme. Deux coquilles préexistantes sont sorties du
même contrôle : `minchatoh` pour מִנְחָתוֹ, qui finit par un ==vav==, et
`tadsheh` pour תַּדְשֵׁא, qui finit par un ==alef==. ==Une règle qui se trompe
est plus lisible qu'une pratique muette== : elle produit une faute qu'on peut
voir.

#### Le het s'écrit `ḥ` depuis le 4 décembre 2026 — et avant, `ch`

**Décision de l'auteur.** Le het prend la lettre savante : `ḥ` (U+1E25, le *h*
avec point souscrit). Il s'écrivait `ch` depuis l'origine du projet.

    avant le 4 décembre 2026     ch        Noach · Chavah · chesed
    depuis                        ḥ        Noaḥ · Ḥawwah · ḥesed

**Trois couches, et elles n'ont pas les mêmes contraintes.** C'est la décision
du 3 décembre, et elle commande tout le reste :

    le TEXTE que le lecteur lit          ḥ    la lettre savante
    les DOSSIERS et les URL              h    l'ASCII simple
    les NOMS DE FICHES                   ḥ    une fiche est une CLÉ de jointure

La troisième ligne a demandé un arbitrage. `slugify` rend `ḥuqqah` pour le texte
et `huqqah` pour un nom sans point : **un nom de fiche en `h` simple aurait rendu
la fiche inerte** — le lecteur touche le mot d'or et rien ne s'ouvre. 60 fiches
sur 440 étaient concernées. Et le repli `ḥ`→`h` dans le pipeline, qui aurait
sauvé la règle partout, refondait `Haran` (הָרָן, he) sur `Ḥaran` (חָרָן, het) —
la collision même que la PR #353 de l'app venait de réparer.

**Pourquoi un `h` dans un chemin coûte cher.** `ḥ` se décompose en `h` +
U+0323 : APFS stocke en NFD, Linux travaille en NFC, et la CI tourne sur Ubuntu.
Le même nom de fichier devient alors deux chaînes selon la machine. En URL il
faudrait l'encoder `%E1%B8%A5`, illisible et ambigu.

> **La lettre savante sert l'œil du lecteur ; un chemin sert la machine.**

**Et les relevés datés gardent la graphie de leur époque.** Décision de l'auteur
du 4 décembre 2026. Quand ce document raconte une passe passée — « `Terah` →
`Terach`, le 8 septembre » —, il garde `Terach`, parce que c'est ce qui a été
écrit ce jour-là. Même principe que `sessions/`, où la frappe de l'auteur n'est
jamais corrigée : ==corriger l'orthographe de ce que quelqu'un a tapé n'est pas
une correction, c'est une réécriture==. Un journal qui se réécrit ne prouve plus
rien.

Donc un `ch` rencontré dans ce document n'est pas forcément une faute : il peut
être ==une citation de l'état d'avant==. Les deux lectures se départagent à la
date.

**Ce que la passe a coûté, mesuré.** 3483 occurrences, 58 fiches renommées, et
une fiche *gagnée* en atteignabilité — 388 → 389. Les deux exclusions sont
déclarées et intactes : le `ch` qui ==nomme== le digramme (159 occurrences) et
le `Bach` allemand que le §2.12 cite pour le khaf (27).

**Et une limite qui vaut règle.** Les noms propres du *Ḥazon Avraham* n'ont pas
été convertis, et c'est délibéré : ce livre ne nous parvient qu'en slavon, par
un grec perdu, et le grec ==n'a aucune pharyngale== — le het et le khaf y tombent
sur le seul chi quand ils ne disparaissent pas. La distinction que `ḥ` existe
pour garder a été détruite deux langues en amont. `lexique/Zucheus.md` porte le
dépliage complet.

> **On ne translittère que ce qu'un témoin porte.** Le §2.9 convertit une lettre,
> jamais une hypothèse.

#### Deux clés pour deux questions — la jointure est stricte, la recherche est tolérante

**Demande de l'auteur du 4 décembre 2026**, et elle complète tout ce qui
précède : *« je veux que tous les mots qu'on écrit — `ḥawwah`, `ḥawah`,
`ḥayah`, `davar`, `dabar` — puissent être retrouvés même si ce n'est pas avec
la lettre que moi j'ai choisie. Si l'user tape un `b` à la place, que le mot
apparaisse quand même. »*

**Ce n'est pas une exception aux trois passes — c'est leur condition.** Plus la
graphie est fidèle au témoin, plus elle s'éloigne de ce qu'un lecteur tapera.
Les deux services sont ==opposés==, et il faut donc ==deux clés== :

    clé de JOINTURE      quelle fiche un mot d'or ouvre        STRICTE
    clé de RECHERCHE     ce que l'user tape pour trouver       TOLÉRANTE

> **Une clé de recherche peut collider. Une clé de jointure ne peut pas.**

C'est l'invariant, et il tient à ==ce que coûte une collision== : en recherche
elle rend plusieurs résultats et ==l'user choisit== ; en jointure elle ouvre la
mauvaise fiche ==en silence==. C'est exactement la faute que la PR #353 de l'app
a réparée en mettant les lettres savantes à l'abri du slug.

#### Ce que la clé de recherche replie

Tout ce qui peut s'écrire autrement, et dans les deux sens — la graphie
d'aujourd'hui comme celle d'hier, puisque le lecteur a pu lire l'une ou l'autre :

    ḥ · Ḥ          →  h      et le DIGRAMME ch de l'ancienne graphie aussi
    kh             →  h      le khaf, qu'un lecteur confondra avec le het
    w · W          →  v      le vav, et son ancienne graphie
    ḇ · b          →  v      le bet, ses deux états
    q              →  k
    sh · ś · š     →  s
    ts · ṣ         →  s
    ʾ · ʿ · ' · ʼ  →  rien   les demi-anneaux et toute apostrophe
    ww · qq · bb   →  w q b  la gémination s'écrase
    tout le reste  →  sans diacritique, en minuscules

**Et la recherche cherche DANS la clé, non son égalité.** Mesuré : `chanokh`
échouait sur `Ḥanokh-qui-marche-avec-Elohim` parce que l'user tape ==un
préfixe==. Les fiches de **Shemot** portent des noms longs et désambiguïsés ;
une égalité stricte les rend introuvables.

#### Ce que ça donne, mesuré sur les 440 fiches

    clés de recherche distinctes              435
    clés qui regroupent plusieurs fiches        5

Et les cinq sont ==exactement les paires que ce document s'est donné du mal à
séparer== :

    « haran »   →   Haran  ·  Ḥaran        le he et le het
    « ham »     →   Ham    ·  Ḥam
    « hayah »   →   ḥayah  ·  hayah
    « kenan »   →   Kenaʿan ·  Qenan
    « seva »    →   Sevaʾ  ·  Shevaʾ

==Ce n'est pas un défaut, c'est le service.== Un lecteur qui ne sait pas encore
que `Haran` le fils et `Ḥaran` la ville sont deux **Shem** ==ne peut pas
choisir==. La recherche lui rend les deux, et leurs fiches le lui expliquent —
ce qui est précisément ce que la séparation du 10 septembre 2026 existe pour
permettre.

**Épreuve de la demande, sur les huit cas de l'auteur :**

    tape « hawah »   → Ḥawwah      tape « dabar »  → davar
    tape « havah »   → Ḥawwah      tape « tob »    → tov
    tape « chavah »  → Ḥawwah      tape « anav »   → ʿanaw
    tape « davar »   → davar       tape « chanokh »→ Ḥanokh-… (par préfixe)

#### Ce que ça demande, et ce n'est pas ce dépôt

Le vault ne cherche pas : il ==écrit==. Cette section est donc ==un contrat
posé pour les liseuses et le site==, et il leur appartient de le tenir. Ce qu'il
leur demande :

- ==un champ de recherche replié== par fiche et par terme émis, à côté de la
  clé de jointure — ==pas à sa place== ;
- ==une recherche par sous-chaîne== sur ce champ ;
- et quand plusieurs fiches répondent, ==les montrer toutes== plutôt que d'en
  choisir une.

==Rien à changer dans le vault==, et c'est voulu : la graphie du corpus ne doit
jamais être rabaissée pour qu'une recherche fonctionne. ==On replie la requête,
jamais le texte.==

#### Le `v` est un bet, et le lecteur a le droit de le savoir

**Écrit le 4 décembre 2026, à la demande de l'auteur**, et sa raison commande la
suite : *« je veux pouvoir le lire et le savoir, et je ne parle pas encore
hébreu pour pouvoir le lire en hébreu. »*

==La translittération est le seul accès à la lettre pour qui ne lit pas encore
l'hébreu.== Un lecteur qui voit `davar` ne peut pas savoir que ce `v` est un
**ב**. Cette section le lui dit.

**Le bet a deux états, et le point les sépare :**

    ב  AVEC dagesh     `b`     [b]    occlusive — les lèvres ferment puis s'ouvrent
    ב  SANS dagesh     `v`     [v]    fricative labio-dentale — la lèvre du bas
                                      contre les dents, le v de « vase »

**C'est le `v` français.** Décision de l'auteur du 16 décembre 2026 : *« Vav
[w], bet [v] »*. La tradition tibérienne, celle dont viennent les points du
témoin, dit le bet sans dagesh [v], labio-dental (Khan, *The Tiberian
Pronunciation Tradition of Biblical Hebrew*, vol. I, OBP 2020, CC BY 4.0,
§I.1.2, p. 150-153 ; KB-0074). ==Ce que le lecteur apprend ici est une lettre,
non un son== : le `v` qu'il lit est un ב, le même signe que le `b`.

*Cette section donnait au bet sans dagesh un [β] bilabial, « reconstruction de
l'hébreu ancien ». Aucune source lue ne le soutient : Khan y voit un trait
secondaire, tiré d'un seul passage de Hidāyat al-Qāriʾ qu'aucune autre source ne
confirme. ==Le témoin ne porte pas de son== — il porte une lettre et un point ;
le son est donné pour que le lecteur l'approche, non comme une attestation.*

**Et l'état est souvent dicté par le mot d'avant, non par le mot lui-même.**
Mesuré sur `sources/he-wlc/` : ==691 squelettes sur 3240== commençant par ב
s'écrivent dans les deux états. `בשדה` paraît avec le point et sans — et c'est
le même mot. Le dagesh lene dépend de ce qui précède et des coupures
accentuelles (Gesenius §21).

    ḥ / kh     deux LETTRES de l'alphabet          ח  et  כ
    w / v      deux LETTRES                         ו  et  ב
    b / v      UNE lettre, deux états — et l'état est contextuel

==C'est pourquoi les trois passes ne sont pas le même geste.== Les deux
premières ont séparé des lettres qui se percutaient. La troisième — rendre le
bet spirant par `ḇ` — ne lèverait aucune confusion depuis que le `w` existe :
elle rendrait ==visible l'identité de la lettre==, ce qui est un autre service,
et celui que l'auteur demande.

#### Le `ḇ` est décidé et il attend l'app — 4 décembre 2026

*Dépassé le 16 décembre 2026 : appliqué le matin, le `ḇ` a été remplacé par `v`
l'après-midi (réforme, règle 2). Cette section reste écrite, comme l'histoire
de la décision.*

**Décision de l'auteur : le bet spirant passera à `ḇ`** (U+1E07, `b` avec macron
souscrit). ==La passe n'est pas lancée==, et le motif est un bloquant mesuré,
non une hésitation.

`slugify` du pipeline décompose en NFD puis ==retire les marques== : le macron
tomberait, et `daḇar` donnerait la clé `dabar`. La lettre savante serait
==effacée de la clé== — exactement le défaut que la PR #353 de `ONTBibleApp` a
réparé pour le het le 28 novembre, en mettant douze lettres à l'abri avant la
décomposition.

    LETTRES_SAVANTES    ḥ Ḥ ṭ Ṭ ṣ Ṣ ḳ Ḳ š Š ś Ś      12 entrées
    il y manque          ḇ Ḇ

**Ce que la passe coûtera, mesuré le 4 décembre** : ==2393 occurrences==,
==52 fiches renommées== — dont `davar`, `kavod`, `tov`, `naviʾ`, `teshuvah`, les
intraduisibles les plus centraux du projet.

==Ne pas la lancer avant que `ḇ` et `Ḇ` soient à l'abri du slug.== Sans cela,
`toḇ` et un `tob` hypothétique tomberaient sur la même clé, et la distinction
qu'on vient d'écrire serait perdue là où elle compte — dans la jointure que le
lecteur touche.

#### Le vav s'écrit `w` depuis le 4 décembre 2026 — et le bet spirant garde `v`

**Décision de l'auteur.** Le ו prend `w`, le ב sans dagesh garde `v`. Le vav
s'écrivait `v` depuis l'origine du projet.

    avant le 4 décembre 2026     v        vayomer · Ḥavah · ʿanavim
    depuis                        w        wayomer · Ḥawwah · ʿanawim

**Le motif est celui du het, mot pour mot.** Le `v` rendait ==deux lettres
hébraïques==, à parts presque égales :

    ב spirant     217    51,2 %     des appariements du vault
    ו consonne    207    48,8 %

    sur le témoin entier : 61,7 % de vav, 38,3 % de bet

**Et la preuve tenait dans un seul mot.** `vayevarekh` / וַיְבָרֶךְ écrivait deux
`v` qui ne sont pas la même lettre — le premier est un ו, le second un ב. Rien
ne le disait au lecteur. ==Dix-huit mots du corpus== étaient dans ce cas.

**Le corpus écrivait déjà le vav en `w`, 35 fois** — `Mahaway` 33 fois avec sa
fiche, `walad` 2 fois en niveau 3 de *Bereshit* 11. Rapport de ==19 contre 1==,
quand le het était à 15 contre 1 avant sa passe. Personne ne l'avait vu parce
que ==chaque mot était cohérent avec lui-même== — la forme exacte que le §2.9
existe pour fermer.

**Treize collisions dormaient dans la racine**, et trois touchaient le
vocabulaire déclaré du projet :

    ʿanawim    עֲנָבִים les raisins 6025    ·    עֲנָוִים les courbés 6035
    Shewaʾ     שְׁבָא le Shem 7614          ·    שְׁוָא la vanité 7724
    gevah      גְּבַהּ la hauteur 1362       ·    גֵוָה l'orgueil 1466

`lexique/ʿanaw.md` déclare `## Source 6035` — ==exactement le numéro qui
collide==. Et sa fiche faisait déjà le départage en prose, écrivant *« un vav »*
contre *« un yod »* : le projet avait rencontré la collision et l'avait résolue
==en la nommant==, faute de pouvoir l'écrire.

#### La règle de décision est positionnelle

Un mot peut porter les deux lettres. Il faut donc trancher ==par position==, et
non par forme :

> **Le Nᵉ `v` de la translittération fait face au Nᵉ {ו consonne ou ב spirant}
> de l'hébreu apparié, dans l'ordre de lecture.**

Un mot dont les deux comptes ne concordent pas ==n'est pas converti== : il entre
au résidu déclaré. Et ==un ו n'est pas toujours une consonne== — il sert aussi de
voyelle, et c'est là que la règle se gagne ou se perd :

    tov       טוֹב      le ו est un holam male, donc une VOYELLE  →  le v est le ב
    Ḥawwah    חַוָּה     le ו porte un dagesh, donc une CONSONNE   →  le w
    kavod     כָּבוֹד    le ו est un holam male                    →  le v est le ב

#### Le dagesh se double, et c'est `Shabbat` qui le prouve

**Décision de l'auteur du 4 décembre 2026**, et elle tranche un cas que la
clause du 12 septembre avait ==explicitement laissé ouvert== : *« On ne tranche
pas. Les deux graphies restent. »*

Le critère n'est ni la cohérence du système ni une convention extérieure.
C'est ==ce que le témoin porte== :

    Shabbat   שַׁבָּת     le ב porte un dagesh   →   le corpus écrit bb, 7 fois
    Ḥawwah    חַוָּה     le ו porte un dagesh   →   donc ww

Le point est ==dans le manuscrit==, et il veut dire *appuie sur la consonne*.
Le corpus le rendait déjà partout ailleurs — `mabbul`, `ḥuqqah`, `gibbor`,
`ḥattat`, `miqqedem`, `wayiqqaḥ`. ==C'était le vav qui faisait exception==, non
l'inverse.

Dix occurrences, huit formes, deux fiches renommées. ==Le coût est nul et
l'information est gagnée== : un lecteur qui voit `Ḥawwah` peut demander pourquoi
deux `w` ; devant `Ḥawah` il n'a rien à demander.

> **On ne translittère pas une convention, on translittère un témoin.**

#### Le het se rend `ḥ` partout, finale comprise


**Écrit le 8 septembre 2026, parce que la pratique existait sans la règle.**

Le tableau des consonnes donne ח → `ḥ` sans distinguer la position, et la
section sur l'alef pose une exception ==pour la finale==. On pouvait donc croire
que le het en avait une aussi. ==Il n'en a pas.==

**La raison est phonétique, et c'est la même qui fonde l'exception de l'alef.**
L'alef finale ne porte pas d'apostrophe parce qu'elle est ==quiescente== : elle
ne se prononce pas, elle sert de support graphique à la voyelle qui précède.

Le het, lui, ==se prononce en finale==. L'hébreu va même jusqu'à insérer une
voyelle pour qu'il le puisse : le ==patach furtif==, un /a/ qui se glisse avant
le het final quand la voyelle précédente ne le permettrait pas. On le voit dans
`רוּחַ` — **ruaḥ**, et non « rouh » —, dans `מִזְבֵּחַ` — *mizbeaḥ* —, dans
`יָרֵחַ` — *yareaḥ*.

==Une lettre qui se prononce se translittère.== L'exception de l'alef ne
s'étend donc pas au het, et il n'y a pas de règle du het final à part : il y a
==la règle du het==, qui vaut partout.

**Le corpus le faisait déjà, et massivement.** Relevé du jour sur les
appariements translittération/hébreu :

    het final rendu `ch`   54 occurrences, 32 formes   Noaḥ, mizbeaḥ, ruaḥ, Metoushelaḥ
    het final rendu `h`    17 occurrences,  9 formes   Terah, Shelah, Kelah, yareah

Et `Noaḥ` seul paraît ==314 fois== dans le corpus. La pratique n'était donc pas
en balance : elle était établie ==à quinze contre un==, et les dix-sept
divergences ne se voyaient pas ==parce que rien ne les rendait comparables==.
C'est la forme exacte que le §2.9 a été écrit pour fermer, et il l'avait laissée
ouverte sur son propre terrain.

**La passe qui a suivi.** ==540 occurrences== reprises, 56 formes, 92 fichiers,
et vingt fiches de **Shemot** renommées avec elles — `Terah` → `Teraḥ` (108),
`Haran` → `Ḥaran` (89 — ==et c'était faux==, voir plus bas), `Nahor` → `Naḥor`
(38), `Het` → `Ḥet` (30).

Trois choses en sont sorties, qu'il faut garder :

- ==deux collisions homographes assumées== — `Hevron` devient `Ḥevron`, et
  `hut` (חוּט, le fil) devient `ḥut`. Le contexte les lève, mais elles
  surprendront ;
- ==l'araméen est resté dehors== — `Ḥobabish`, `Shemiḥazah` : le §2.9 ne
  légifère que sur l'hébreu. ==Cette réserve est levée le jour même== : voir
  « Ce que cette règle ne tranche pas encore », où l'araméen rejoint le système.
  ==À trancher par l'auteur== ;
- ==un chantier annoncé qui n'existait pas==, et il vaut d'être gardé pour
  cela. J'avais relevé que `Ḥiwwi`, `Ḥamati`, `Ḥitti` et `Ḥorim` ont pour
  hébreu `הַחִוִּי`, `הַחֲמָתִי` — donc que la translittération ==avalait
  l'article==, et qu'il faudrait `ha-Ḥiwwi`.

  ==Le contexte le dément en une ligne :== le corpus écrit *les [[Ḥiwwi]]
  (\*Ḥiwwi\* / הַחִוִּי)*. ==Le français porte déjà l'article==, et l'hébreu cité
  porte le sien parce que le verset l'a. Écrire `ha-Ḥiwwi` donnerait *« les
  ha-Ḥiwwi »* — un article doublé. C'est le traitement de ==tous les ethnonymes==
  de la table des nations, het ou non : `Arwadi / הָאַרְוָדִי`,
  `Emori / הָאֱמֹרִי`.

  La convention se lit donc ainsi, et elle n'était nulle part écrite : on
  translittère ==l'article quand on cite un syntagme du verset== — `hazahav` pour
  הַזָּהָב, « l'or » —, et ==la forme nue quand on nomme un peuple ou une
  personne==, le français fournissant l'article. Le `ha-` du §2.6 vise autre
  chose : les noms que l'ONT ==forge== — *El ha-Qolossiyim*, **Ruaḥ ha-Qodesh**,
  **ha-satan** —, où l'article fait partie du nom.

  ==C'est le second chantier fantôme de la journée==, après les « vingt-deux
  marqueurs déséquilibrés » du §13.2, et il a le même profil : un relevé bien
  formé, produit sans regarder ==une seule occurrence en contexte==.

**Et une quatrième, relevée deux jours plus tard : la passe avait fondu deux
Shemot.** ==La liste blanche avait pris un he pour un het.== Les 89 `Haran`
n'étaient pas le même mot :

    הָרָן   he    Gn 11:26, 27 (×2), 28, 29, 31   le fils de Teraḥ, père de Lot
    חָרָן   het   Gn 11:31, 32 ; 12:4, 5           la ville où Teraḥ s'arrête

Deux lettres, deux **Shem**, deux référents — ==une personne et un lieu==. La
passe les a rendus tous deux par `Ḥaran`, et le corpus a porté deux jours
==une homonymie qu'aucun manuscrit ne connaît==. Pis : les gloses verrouillées
de *Bereshit* 11 se sont mises à ==l'expliquer== — « les deux formes sont
identiques en translittération française », « l'homonymie n'est pas fortuite
dans un texte où les **Shem** portent la destinée ». ==Un artefact d'outil relu
comme un fait du texte==, et commenté comme tel dans un fichier verrouillé.

**La règle qui l'interdisait était déjà écrite, une section plus haut.** Celle
du he final : *« אֱלִישָׁה, fils de [[Yawan]] en *Bereshit* 10, finit par un he. אֱלִישָׁע, le
**naviʾ**, finit par un ayin. Deux lettres, deux noms, deux personnes. Les
rendre tous deux par `Elisha` ferait porter une seule graphie à deux Shemot
distincts. »* ==Le même cas, sur l'initiale au lieu de la finale== — et la passe
l'a produit le jour même où cette phrase était écrite. Une règle n'empêche que
ce qu'on pense à lui soumettre.

**Ce que ça apprend sur l'instrument.** Une liste blanche protège de ce qu'elle
==exclut==, jamais de ce qu'elle ==inclut==. Celle-ci avait été bâtie pour que
*Pharaon*, *Euphrate* et *orphelin* ne soient pas touchés, et elle a tenu cette
promesse-là ; ==personne ne lui a demandé si les formes qu'elle contenait
étaient bien celles qu'elle croyait==. Le contrôle qui manquait ne coûtait rien
— ==regarder l'hébreu du mot avant de changer sa translittération== —, et c'est
lui qui a tranché la séparation : une requête sur `sources/he-wlc/Gen.jsonl`,
où les lemmes Strong séparent le 2039 du 2771a sans qu'on ait à en juger.

**Séparés le 10 septembre 2026**, sur décision de l'auteur : le fils redevient
`Haran`, la ville reste `Ḥaran`. ==51 occurrences converties==, `lexique/Haran.md`
écrite, `lexique/Ḥaran.md` rendue à la ville seule, et les gloses de *Bereshit*
11 qui expliquaient l'homonymie réécrites — ==elles disaient une chose qui
n'était plus vraie==.

**Une famille entière avait échappé au relevé, et la cause est instructive.**
`Yitshaq` (יִצְחָק) et les deux formes verbales de sa racine — `vayitshaq`
(וַיִּצְחַק, *et il rit*), `vatitshaq` (וַתִּצְחַק, *et elle rit*) — écrivaient
le het en `h`, ==24 occurrences dans 10 fichiers==. Corrigées en `Yitsḥaq`,
`wayitsḥaq`, `watitsḥaq`.

Le filtre les avait manquées ==parce qu'il excluait tout `h` précédé de `s`, `c`
ou `k`==, pour ne pas compter les digrammes `sh`, `ch`, `kh` comme des het nus.
La garde était juste, et elle a créé un angle mort ==exactement là où la graphie
était ambiguë== : dans `Yitshaq`, `ts` + `h` se lit `tsh`, une suite qui
n'existe pas dans le système.

==C'est le meilleur argument pour la nouvelle graphie==, et il ne vient pas de
la règle mais de l'instrument : `Yitsḥaq` sépare ce que `Yitshaq` fondait. La
même glose de *Bereshit* 17 écrivait d'ailleurs `tsaḥaq` — juste — et
`vayitshaq` — faux — pour la même racine, dans la même ligne.

**Et le relevé du chantier `kh` était incomplet.** Trois formes portaient encore
un het écrit `kh` — `akhuzat` (7), `akhoranit` (2) —, corrigées avec cette
passe. Une troisième, `beiqekha` pour `בְּחֵיקֶךָ`, ==ne rend pas le het du
tout== : ce n'est pas une graphie fautive mais une omission. ==À reprendre.==

#### Les deux graphies vivent ensemble, et la fiche dit pourquoi

**Décision de l'auteur du 12 septembre 2026, prise sur la mesure.** Le corpus
écrit la gémination ==86 fois== et ne l'écrit pas ==453 fois== — cinq contre un.
`mabbul`, `wayiqqaḥ`, `Tsillah`, `miqqedem` la portent ; `**ʾishah**`,
`wayomer`, `wayarʾ`, `**ruaḥ**` ne la portent pas.

==On ne tranche pas.== Les deux graphies restent, elles retombent sur la même
fiche, et ==la fiche explique pourquoi il y en a deux==.

**Le motif, dans les mots de l'auteur** : *« autant garder les deux, ça permet
de comprendre, et de relever une subtilité du texte, de faire voyager encore. »*

C'est le critère des six ==ruachim== appliqué à un cas où l'on attendait une
règle d'orthographe. Normaliser aurait été commode et ==aurait effacé un fait de
la langue== : le dagesh fort est une consonne redoublée, il s'entend chez qui le
prononce bien, et le lecteur qui rencontre `vayiqaḥ` d'un côté et `wayiqqaḥ` de
l'autre ==a quelque chose à apprendre==, pas une coquille à subir.

**Ce que ça demande, et c'est une obligation, non une tolérance :**

- ==les deux graphies se déclarent aux `## Formes`== de la fiche, pour que le
  mot reste touchable quelle que soit celle que le corpus porte ;
- ==la fiche explique le dagesh fort== là où le mot en a un : ce qu'il est, ce
  qu'il redouble, et pourquoi les deux écritures sont justes. Sans cette
  explication, la décision se dégrade en négligence — et ==deux graphies non
  expliquées sont exactement ce que le §2.9 existe pour fermer==.

**Ce que la décision ne couvre pas.** Elle vaut pour ==une même forme écrite de
deux façons==. Elle ne vaut pas quand la gémination ==sépare deux mots== : là,
l'écrire n'est plus un choix de rendu mais la condition pour que le lecteur ne
soit pas envoyé ailleurs. C'est le cas ci-dessous, et il reste tranché.

#### La gémination s'écrit quand elle sépare — `yamim` les jours, `yammim` les mers

**Décision de l'auteur du 12 septembre 2026.** Le corpus écrivait ==la même
graphie pour deux mots différents==, et il le faisait ==dans la même parashah== :

    (*yamim* / יַמִּים)   les Mers    *Bereshit* 1, v.10
    (*yamim* / יָמִים)    les jours   *Bereshit* 1, v.14

Treize lignes d'écart dans un même fichier. C'est le cas de `Haran` / `Ḥaran`
du 8 septembre rencontré une seconde fois — ==deux mots que l'hébreu n'a jamais
confondus, rendus par une seule graphie française==.

**Et la section voisine annonçait ne pas pouvoir trancher.** Elle pose que ==les
voyelles ne sont pas fixées ici== et ajoute *« rien n'a encore divergé »*.
Quelque chose venait de diverger. Mais ==la voyelle n'est pas ce qui sépare ces
deux mots== :

    יַמִּים   mem ==à dagesh fort== — la lettre compte double
    יָמִים    mem ==simple==

Le premier est le pluriel de יָם, la mer, ==dont la racine est géminée== :
le pluriel rend la seconde mem que le singulier avait absorbée. Le second est le
pluriel du jour, qui ne redouble rien. ==Ce qui les sépare n'est donc pas une
voyelle, c'est une consonne== — et le §2.9 n'a jamais décliné d'écrire les
consonnes.

**La règle.** ==La gémination qui appartient au mot s'écrit, en doublant la
lettre latine.==

    יַמִּים     yammim      les mers
    יָמִים      yamim       les jours

**Ce n'est pas une graphie forgée pour l'occasion : le corpus écrit déjà
celle-là, et il l'écrit pour ce mot-ci.** *Bereshit* 13 rend וָיָמָּה, *vers
la mer*, par `veyammah` — ==la même mem géminée du même mot, déjà doublée==. Le
vault portait donc les deux graphies de la même racine, l'une au directionnel et
l'autre au pluriel, ==sans que rien ne les rende comparables==. C'est la forme
exacte que le §2.9 existe pour fermer, rencontrée une fois de plus sur son
propre terrain.

Le reste du corpus va dans le même sens partout où la lettre géminée est une
mem — `ʾammah`, `Ben-Ammi`, `Ammon`, `Dammesek`, `meʿammeha` — et hors de la mem :
`mabbul`, `ḥattat`, `ḥuqqah`, `gibbor`, `tsippor`, `miqqedem`, `ḥiddeqel`,
`qallel`, `ḥallon`, `wehinneh`.

==Et la passe de cette nuit en est déjà une application==, faite avant que la
règle soit écrite : le qof à dagesh fort est passé à `qq` partout, parce que le
même וַיִּקַּח s'écrivait `vayiqaḥ` dans une parashah et `wayiqqaḥ` dans une
autre. La règle ci-dessus ne fait que dire de quoi cette passe était un cas.

**Le garde-fou, et il décide de presque tout le reste.** ==On écrit la gémination
qui appartient au mot ; on n'écrit pas celle qu'un article ou une préposition
attachée produit.==

L'article hébreu se colle au mot et ==redouble sa première consonne==. הַיָּמִים
n'est pas un autre mot que יָמִים : c'est le même, avec son article. Doubler
ce redoublement-là ferait de *Divrei Hayamim* un *Divrei Hayyamim*, et de
`hamayim` un `hammayim`. ==Le corpus ne le fait pas==, et il a raison : ce n'est
pas le mot qui a changé, c'est ce qu'on lui a mis devant.

    יָמִים       yamim        le mot
    הַיָּמִים     hayamim      le même, avec son article
    יַמִּים      yammim       un autre mot

**Ce que la décision coûte, mesuré.** ==Une occurrence==, dans un brouillon :
*Bereshit* 1, v.10. Les quatre autres `yamim` du corpus sont tous des jours —
*Bereshit* 1 v.14, *miqets yamim* (*Bereshit* 4), *ben-shemonat yamim*
(*Bereshit* 17), *baʾim bayamim* (*Bereshit* 18) — et le nom du livre *Divrei
Hayamim* avec eux. ==Aucun ne bouge.==

**Un chantier ouvert, mesuré et non traité.** Relevé du jour sur tous les
appariements translittération / hébreu du vault, `sessions/` exclu :

    gémination propre au mot     72 écrites    99 non écrites
    gémination d'article         27 écrites   145 non écrites

La seconde ligne dit que le garde-fou ci-dessus est ==la pratique largement
majoritaire==, à cinq contre un — mais non unanime : `hassadeh` double l'article
quand `hamayim`, `hazahav`, `hashamayim` et `hayom` ne le doublent pas.

La première dit que la règle ==n'est pas encore appliquée partout==. Le cas le
plus net est `ʿamim` (*Bereshit* 17, verrouillé), qui écrit une mem simple quand
`Ben-Ammi` et `Ammon` — ==le même mot, la même mem== — en écrivent deux. C'est
exactement le défaut de `yamim`, ==sur un mot où rien ne se percute== : il ne se
voit donc pas, et il est là.

==À trancher par l'auteur== : une passe générale sur les 99, ou la règle
appliquée au fil de l'écriture. Cette section fixe la graphie ; elle ne décide
pas de la passe.


#### Ce que cette règle ne tranche pas encore

- ==La règle vaut pour l'araméen aussi== — décision de l'auteur du 8 septembre
  2026. C'est ==le même alphabet, les mêmes lettres, les mêmes valeurs==, et le
  corpus le faisait déjà sans que rien ne l'ait écrit : `ḥelmin` (חלמין),
  `ḥabala` (חבלא), `qebalah` (קבלה), `ovadkhon` (עובדכון) suivent tous le
  système. Deux mots seuls divergeaient, corrigés avec cette décision —
  `Ḥobabish` (חובבש) et `Shemiḥazah` (שמיחזה), qui écrivaient leur het en `h`
  et en `kh`.

  ==L'exception de `**ʿirin**` a été posée, puis retirée, puis remise.== Ce
  va-et-vient vaut d'être gardé parce qu'il montre ==deux critères qui ne
  posaient pas la même question==.

  Elle avait été posée le 7 septembre au motif que l'araméen marquerait le ayin
  initial. ==Le corpus la contredisait dans sa propre langue== — `ʿAzazel`
  (עזאזל) et `ʿovadkhon` (עובדכון) ont le même ayin initial et ne portaient
  aucune marque —, et le 8 septembre elle est tombée sur un critère
  ==linguistique== : le demi-anneau ne note pas une lettre, ==il coupe une
  syllabe==. Sans lui, `malʾakh` se lirait `malakh`, les deux `a` fondus. À
  l'initiale il n'y a rien à couper, donc rien à marquer.

  Le 9 septembre, l'auteur a adopté la convention savante entière, et la marque
  est revenue — ==non parce que le critère précédent était faux==, mais parce
  qu'il répondait à *qu'est-ce qui s'entend ?* quand la convention savante
  répond à *quelle lettre est là ?*. Le terme s'écrit `**ʿirin**`, et
  `ʿAzazel` et `ʿovadkhon` avec lui.

  *(La formule qui avait servi à écarter la convention savante — ==on ne prend
  pas la moitié d'un système== — est celle qui a fini par la faire adopter en
  entier.)*
- Les voyelles ne sont pas fixées ici. Le corpus écrit `e`, `a`, `o`, `i`, `ou`
  selon l'oreille, sans système déclaré. ==Cette puce disait « et rien n'a encore
  divergé »== jusqu'au 12 septembre 2026, où `yamim` a divergé — les mers et les
  jours sous une seule graphie. La section ci-dessus le tranche ==sans toucher
  aux voyelles== : ce qui sépare ces deux mots-là est une consonne géminée. Les
  voyelles restent donc libres, et cette puce reste vraie — mais elle ne peut
  plus servir de preuve que rien ne divergera.

#### Deux divergences relevées et corrigées

**`Khanokh` → `Ḥanokh`**, le 29 août 2026. חֲנוֹךְ commence par un **het**, donc
`Ch` — le seul mot du corpus qui écrivait le het en `kh`, sans doute par
contagion de « Hénoch ». 115 occurrences, et les dossiers `38. khanokh` des deux
arborescences renommés : le livre n'étant pas encore écrit, le renommage était
gratuit, exactement le moment que le §2.6 décrit pour les identifiants.

**Cinq formes, le 8 septembre 2026 — et la passe précédente n'était pas close.**
Relevé exhaustif du dépôt : ==101 occurrences== écrivaient un het en `kh`.

    khuqqah / Khuqqah / khuqqot   →   ḥuqqah / Ḥuqqah / ḥuqqot     92
    khazah  (חָזָה)                →   ḥazah                           4
    khemar  (חֵמָר)                →   ḥemar                           2
    Khanokh (חֲנוֹךְ)               →   Ḥanokh                          2
    khanak  (חָנַךְ)                →   ḥanak                           1

Les deux derniers `Khanokh` sont ==le reste de la passe du 29 août==, que ce
document annonçait pourtant terminée. Et `khanak` paraissait ==sur la même ligne
que `Ḥanokh`==, dans la glose qui en donne la racine : deux graphies du même
het, à quinze caractères l'une de l'autre, dans un fichier verrouillé.

**Ce que le relevé a écarté, et c'est la moitié du travail.** Un balayage
mécanique aurait corrigé quatre formes de plus, toutes à tort :

- `khen` — ==כֵן, un vrai khaf==. C'est la formule d'accomplissement du §2.4,
  *wayehi khen*. Dix occurrences justes, qu'un remplacement en masse aurait
  détruites ;
- `kha`, `khaf`, `khol`, `khshad` — ==tous des khaf== (כְּ, כ, כֹּל) ;
- `Kheruvim` et `Khalneh` figuraient ici ==à tort==, et la contradiction se
  voyait dans la ligne même : l'hébreu qu'elle citait — כְּרֻבִים, כַּלְנֵה —
  ==porte un dagesh==, donc un kaf occlusif, donc `k`. Corrigés le 8 septembre
  2026 en `Keruvim` (17 occurrences) et `Kalneh` (6), fiches renommées avec.
  ==Un relevé qui cite son propre contre-exemple sans le lire== ;
- `khata` — c'est ==le contre-exemple pédagogique== de la section ci-dessus, qui
  cite la graphie fautive pour l'interdire. La corriger aurait effacé la règle ;
- `ḥanikh`, `hanakh` — un het rendu ==par `h` seul==, ce qui est ==un autre
  chantier==. Voir ci-dessous.

Et `sessions/` est ==exclu du balayage== : ce sont les transcriptions de
conversations de l'auteur, où sa propre frappe est archivée. Trente-quatre
`Khanokh` y subsistent, et ils doivent y subsister — ==corriger l'orthographe de
ce que quelqu'un a tapé n'est pas une correction, c'est une réécriture==.

**Un chantier ouvert, mesuré et non traité : le het rendu `h`.** ==98
appariements== où l'hébreu porte un ח et la translittération un `h` sans `ch` —
*Teraḥ* (תֶּרַח), *Naḥor*, *Shelaḥ*, *Chavila*, *Ḥobabish*, *mishpeḥotam*. Il est
==bien plus délicat== que celui-ci : le het y est souvent ==final==, et un het
final après voyelle ne se traite pas comme un het initial. Plusieurs de ces
formes sont en outre des noms propres déjà fixés dans des chapitres verrouillés.
==À trancher par l'auteur== : ce document ne dit rien du het final, et c'est
précisément le trou que le §2.9 avait vocation à fermer.

### 2.10 Les Shemot — la troisième couche, `[[Nom]]`

**Décision de l'auteur du 29 août 2026.** Les noms propres reçoivent leur propre
couche : ils deviennent **touchables** et portent chacun une fiche, aussi tenue
que celle d'un intraduisible — sans devenir des intraduisibles.

**Pourquoi ils ne sont pas des intraduisibles.** `**ḥesed**` reste en hébreu
parce que « bonté » rate quelque chose : le mot est *intraduisible*. `Avraham`
n'est pas intraduisible, il est **non traduit** — le §4.12 l'impose déjà, et
pour une autre raison. Confondre les deux ferait promettre au lecteur une fiche
de concept là où il y a un **Shem**.

**Pourquoi ils méritent mieux que l'accentuation.** Le bordeaux dit « ceci est
une personne, un lieu » et s'arrête là. Or un **Shem** *porte* — ==Avraham== est
« père d'une multitude », ==Ḥawwah== « la vivante », ==Peleg== le partage,
==Bavel== la confusion. Le §3.2 le dit du **Shem** lui-même : *l'acte d'existence
fonctionnelle*, et *nommer c'est faire entrer dans l'ordre*. Une couche qui ne
contient que des Shemot mérite le nom de la chose qu'elle contient.

#### La marque

`[[Nom]]` — le lien natif d'Obsidian.

Il a été retenu sur trois faits, non sur le goût :

- il **se voit en écrivant**, comme `==…==` ; c'est le critère qui avait fait
  écarter une marque inventée ;
- le pipeline le **reconnaissait déjà** (`inline.rs`, étape 4 de sa grammaire) et
  le corpus n'en comptait **aucun emploi** — rien à migrer ;
- et il travaille pour le traducteur : `lexique/<Nom>.md` étant une vraie note,
  `[[ʾAvraham]]` devient ==cliquable dans Obsidian même==. On touche le nom dans
  l'éditeur, on arrive sur la fiche. Aucune autre marque ne fait ça.

#### Ce que chaque marque produit dans La Bible ONT

| écriture | rendu | touchable |
|---|---|---|
| texte nu | encre | non |
| `==mot==` | bordeaux `#862742` / `#D87994` | non |
| `[[Nom]]` | **terre brûlée `#603518` / `#AA7550`** | **oui** → fiche de **Shem** |
| `**mot**` | or, semi-gras | **oui** → fiche de lexique |
| `*mot*` | italique | non |

#### La couleur, et pourquoi celle-là

Le design system raisonne en écart perceptuel **CIE Lab**, avec un plancher
déclaré : *sous ΔE 25, une couleur ne se distingue plus de façon fiable dans un
texte courant.* La terre brûlée tient les trois écarts —

    ΔE 34 de l'or profond · ΔE 33 du bordeaux · ΔE 29 de l'encre

**Un vieil or aurait été plus beau, et il était impossible.** L'espace chaud est
déjà occupé : l'or tient le jaune-brun, le bordeaux le rouge, et tout vieil or
tombe entre les deux — bronze à ΔE 11 de l'or, brun doré à 17, cuivre à 20. Le
lecteur ne saurait plus si un mot doré est un concept ou un nom. La terre brûlée
est le ==seul ton chaud qui s'en sorte==, et elle y arrive en descendant assez
bas pour frôler l'encre.

Sur fond sombre elle remonte à `#AA7550`, à teinte constante — même logique que
le bordeaux qui devient `#D87994`, et pour la même raison : elle disparaîtrait
dans le noir.

**Deux exigences distinctes, et il faut les deux.** Le ΔE mesure l'écart *entre
marquages* — que l'or, le bordeaux et la terre brûlée ne se confondent pas. Le
**contraste** mesure l'écart *au fond* — que le mot se lise. Une couleur peut
tenir la première et manquer la seconde.

C'est arrivé ici : la première valeur de nuit proposée, `#A3704D`, tenait ses
trois ΔE et ne donnait que ==4,34:1== sur le thème sombre, sous le seuil AA du
WCAG. Relevé par la session iOS, qui a le jeton de fond que le vault n'a pas.
`#AA7550` donne 4,68:1 sur sombre et 4,95:1 sur mystique, tous les ΔE restant
au-dessus du plancher.

Contrastes des deux valeurs, sur les fonds où chacune sert :

    #603518   parchemin 9,57:1   clair 10,40:1
    #AA7550   sombre     4,68:1   mystique 4,95:1

Et une couleur ne se juge que sur **les fonds où elle sert** : mesurer la valeur
de nuit sur le parchemin ne veut rien dire, elle n'y paraît jamais.

**La valeur n'est pas commune entre les dépôts — seul le nom l'est.** C'est le
site qui l'a établi, en refusant de reprendre `#AA7550` sans la mesurer : sa
nuit est une aubergine `#18090D`, et sa surface de verset désigné `#261016`.
Sur celle-ci, `#AA7550` donne ==4,60:1== — au-dessus du seuil AA, mais très en
dessous du plancher que le site s'est fixé, ==6,5:1==, qui est celui de son
`encre-douce` et de son `accentuation`. Le Shem y serait ==la couleur la plus
faible du site==.

Il emploie donc `#BA8C6C` — même teinte à 24,4°, même saturation, clarté
relevée de 47,1 % à 57,6 % : 6,51:1 sur sa nuit, 6,04:1 sur sa surface.

**Et l'app l'a rejoint, par sa propre mesure.** Le relevé du site l'a fait
regarder le bon chiffre : `#AA7550` tenait AA à 4,66 sur son thème sombre, et
==aurait été le marquage le plus faible de ses thèmes sombres==, quand son or y
donne 9,80 et son bordeaux 6,15. Or son `ONTColors.swift` écrit du bordeaux
qu'il a été remonté à *« 6,1:1 — au-delà du seuil AA »*. ==Le projet s'est donc
donné un standard plus haut qu'AA, écrit nulle part et tenu partout.==

Le Shem s'y range : `#BA8C6C` des deux côtés, 6,12 sur sombre et 6,51 sur
mystique — à hauteur du bordeaux. Les deux dépôts ont convergé sur la même
valeur ==sans se la copier==, chacun l'ayant dérivée de son propre fond. C'est ce
que la règle prédisait, et le fait qu'ils tombent au même endroit ne la contredit
pas : ==leurs fonds sombres se ressemblent, leurs fonds clairs non==.

Ce n'est pas une divergence à réduire, c'est ==la bonne façon de faire==. Le
précédent existe déjà avec `mystique`, dont le site est la référence et l'app la
transposition. Ce qui doit être commun est ==la teinte et le nom de la couche== ;
la valeur se remesure sur chaque fond, et une valeur juste ici n'a aucune raison
de l'être ailleurs.

**Et la règle se démontre, elle ne s'affirme pas.** Le site a dérivé sa valeur
==en partant de la mauvaise== — je lui avais transmis `#A3704D`, écartée deux
jours plus tôt. Mise en teinte, sa dérivation tombe pourtant sur la ligne de la
valeur courante :

    #AA7550   l'app     teinte 24,7°   saturation 36,0 %   clarté 49,0 %
    #BA8C6C   le site   teinte 24,6°   saturation 36,1 %   clarté 57,6 %

Teinte et saturation identiques ==au dixième== ; seule la clarté bouge. Ce n'est
donc pas une autre couleur : c'est la même, ==avec la clarté remesurée sur le
fond d'arrivée==. La teinte a traversé intacte alors même que la valeur
transmise était fausse — ce que la règle prédisait, et qui se vérifie ici par le
calcul plutôt que par l'accord entre sessions.

**Et le gravier était que rien ne mesurait les couleurs.** Les feuilles de style
écrivaient leurs ratios ==en commentaire==, et aucun contrôle ne les relisait.
Le site a posé
`aucune_couleur_de_texte_ne_descend_sous_le_plancher_de_la_rampe`, éprouvée en
la faisant échouer sur la valeur fautive — un instrument validé sur un cas dont
on connaît la réponse.

#### Les fiches

Elles vivent dans `lexique/`, comme celles des intraduisibles, et suivent
**exactement** le §2.5 ter : sa forme — titres intermédiaires compris — et le critère des
six ==ruachim== — faire voyager le lecteur *à l'intérieur* de l'époque plutôt que
lui décrire l'époque du dehors.

Ce qu'une fiche de **Shem** doit porter, quand le corpus le donne : ce que le
nom veut dire, qui le porte et quelle fonction il tient, ce que le récit fait de
son sens, et — pour un lieu — où il se trouve et ce qu'il pèse dans le monde du
texte. Jamais l'article d'encyclopédie : la scène, comme partout ailleurs.

#### Une fiche par personne — décision de l'auteur, rappelée le 16 décembre 2026

**Ses mots :** *« c'est une fiche par personne, c'est déjà une question qu'on a
eu l'occasion d'aborder à Ḥanokh »*. Le précédent date de l'ouverture de la
couche (#46, 30 août 2026) : le fils de Qayin et celui qui marche avec
**ʾElohim** portent le même **shem**, et chacun a sa fiche. ==Une fiche de
**shem** porte une personne, ou un lieu ; jamais un nom et la liste de ses
porteurs.==

**Pourquoi l'écrire.** La règle ne vivait que dans les fiches. Le 16 décembre,
une consigne d'écriture a dit l'inverse — « une fiche pour le nom, qui
distingue les porteurs » —, et des fiches écrites ce jour-là ont réuni
plusieurs personnes sous un seul nom. Une règle qu'aucun texte ne porte ne se
compare à rien (§2.9).

**Le nom de la fiche : un descripteur pour chacun.** Décision de l'auteur, au
sélecteur, le même soir. Quand plusieurs personnes portent un nom et qu'il en
faut plusieurs fiches, ==aucune ne garde le nom nu== : `Ḥanokh-fils-de-Qayin`
et `Ḥanokh-qui-marche-avec-ʾElohim`, et non `Ḥanokh` et un autre. Le
descripteur se choisit ==comme les Hébreux distinguaient deux hommes du même
nom== — *« on fait [comme] les Hébreux faisaient »* : par le père (*ben*,
« fils de »), par la fonction (*ha-naviʾ*), par le lieu, selon ce que le texte
fait lui-même pour cette personne. `Lamekh-fils-de-Metoushelaḥ`,
`Natan-le-naviʾ`, `Shaʾul-de-Tarsos`. ==Un lieu se nomme dans sa langue
d'origine==, jamais dans sa forme française : *Tarsos* (Ταρσός, §2.1), non
« Tarse » — décision de l'auteur du même soir.

Le lien garde le nom que le lecteur lit : `[[Shaʾul-de-Tarsos|Shaʾul]]`.

**Le titre d'une fiche se lit, le nom du fichier est une clé.** Décision de
l'auteur, relayée par la session iOS : *« c'est quoi cette UX éclatée, mets
plutôt "Lamekh, fils de…" »*. La ligne `# …` d'une fiche à descripteur porte le
nom lisible, et l'app l'affiche (#729 de l'app) : `# Lamekh, fils de
Metoushelaḥ`, `# Natan, le naviʾ` — une virgule devant une apposition, aucune
devant un lieu (`# Shaʾul de Tarsos`). Le fichier, lui, garde la clé.

**Ce qui en découle.**

- ==Chaque personne de la Bible a sa fiche, sans exception==, décision de
  l'auteur du 23 décembre 2026 : *« je veux une fiche pour chaque personne, sans
  exception »*. Elle remplace la règle qui n'en donnait qu'aux noms touchés par
  un lien. Même celui dont le texte ne dit que le nom en a une, courte, qui dit
  ce que le texte donne et où il se tait.
- ==Une personne que le texte montre sans la nommer a sa fiche== — la femme de
  Lōt, la Samaritaine. Son titre dit qui elle est, sa Source s'écrit
  `— · *(le texte ne donne pas son nom)*`, et elle n'a pas de rubrique
  Prononciation. Un nom qu'un texte plus tardif lui donne se cite avec sa source.
- ==Une figure que quelqu'un raconte a sa fiche aussi, marquée « figure »==,
  décision de l'auteur du 1er janvier 2027 : le fils qui part au loin, la
  bien-aimée du Cantique, les cavaliers de l'*Apocalypse*. La fiche dit dès ses
  premières phrases qui raconte cette figure et à qui, et sa Source s'écrit
  `— · *(figure de parabole)*` (ou *de poème*, *de vision*, *d'exemple*,
  *de parole prophétique*, *d'un récit inventé*). Personne ne doit la prendre pour quelqu'un qui a vécu.
- ==Deux personnes que rien ne distingue partagent une seule fiche==, décision
  du même jour : les deux espions de *Yəřīḥō*, les deux témoins contre *Nāvōth*.
  C'est la seule exception à la règle, et elle ne vaut que si le texte ne donne
  à aucun un geste ou une parole à lui. La Source s'écrit
  `— · *(le texte ne donne pas leurs noms)*`.
- ==Quand l'hébreu nomme quelqu'un autrement, il a sa propre fiche.== Les listes
  savantes rangent Shéshbatstsař sous Zəřubbāvèl et Bədān sous Bāřāq ; le texte
  ne le fait pas, l'ONT non plus (§4.11). La fiche présente le rapprochement et
  ne le tranche pas.
- ==La carte des personnes dit qui est qui, mot par mot== :
  `sources/personnes/he-wlc/<Livre>.json`. Elle l'emporte sur le numéro de
  Strong, qui numérote un nom et non une personne. Un nom de peuple (« les
  Ləwiyyīm ») n'ouvre pas la fiche de l'ancêtre, et *Ésaïe* 7:14 n'ouvre pas celle
  de Yéshūaʿ : l'hébreu ne fait pas ce lien.
- ==Le nom d'un fichier de personne porte une majuscule==, et ne diffère jamais
  d'une autre clé par la seule casse : sur un Mac, `Malkah.md` et `malkah.md` sont
  un seul fichier. `scripts/verifier-les-personnes.py` le garde.
- ==Un numéro de Strong ne va qu'à une seule fiche, et seulement si elle est
  juste partout où le lecteur touche le nom.== Le témoin numérote le nom, non la
  personne. Quand le corpus écrit fait paraître les deux porteurs dans le texte
  hébreu, ==aucun ne prend le numéro== : les deux écrivent `— · <hébreu>`, le nom
  reste inerte, et une note dit pourquoi. Quand un seul y paraît, il le prend.
  La règle donnait le numéro à celui que le témoin nomme le plus ; corrigée le
  23 décembre 2026, après mesure : en *Genèse* 11:22-25, toucher [[Naḥor-fils-de-Serug|Nāḥōř]]
  fils de Səřūg ouvrait la fiche de son petit-fils. Un mot inerte vaut mieux
  qu'un mot qui envoie ailleurs (§2.5 ter).
- ==Un nom sans témoin hébreu le dit aussi== : `— · אוהיה` pour un nom araméen
  de Qumrân, sans voyelles comme sur le fragment ; `— · *(aucun témoin
  hébreu)*` pour un nom qui ne nous vient que du slavon. Une forme restituée par
  les savants s'explique dans le corps de la fiche, jamais en tête.
- ==Un homme qui porte deux formes de son nom== n'a qu'une fiche, et les liens
  de l'autre forme s'écrivent `[[Clé|autre forme]]`.

#### Chaque nom s'ouvre, et le titre dit `## Le **Shém**` — 24 décembre 2026

**Décisions de l'auteur.** *« attention à bien mettre chaque prénom en
shemot »*, puis *« vérifie tous les noms qui devraient s'ouvrir et qui ne
s'ouvrent pas »* : ==tout nom propre qui a sa fiche est un lien, à chaque
emploi==, dans les unités comme dans les fiches, et non à la première
occurrence seulement. Le lecteur touche le nom là où il le lit.

- ==Le nom de la fiche elle-même reste nu== : un lien vers la page qu'on lit
  n'ouvre rien.
- ==Entre plusieurs porteurs, on lit le passage== : le lien mène à la personne
  ou au lieu dont la phrase parle, `[[Shaʾul-de-Tarsos|Shāʾūl]]`. Un nom qu'on
  ne sait pas attribuer reste nu ; un lien faux envoie le lecteur ailleurs sans
  le dire.
- ==Un nom sans fiche en demande une==, personne ou lieu.
- ==Un titre de livre en italique n'est pas un nom de personne== : *Yōnāh* le
  livre ne mène pas à la fiche de Yōnāh.
- ==La rubrique qui explique un nom s'intitule `## Le **Shém**`==, avec la
  majuscule et le jeton : le mot est touchable jusque dans le titre.

#### Le nom de Dieu prend sa majuscule dans les noms qui le portent — 1er janvier 2027

**Décision de l'auteur.** Un nom *théophore* (du grec *theos*, « dieu », et
*phoros*, « qui porte ») contient celui de Dieu. ==Ce nom garde sa majuscule à
l'intérieur de l'autre== : *ŘāfāʾÉl*. Le lecteur voit où il se tient sans ouvrir
la fiche. Ses mots : *« quand c'est un shem théophore, je veux que le Shem de YHWH
soit mis en majuscules »*.

| ce que le nom porte | on écrit |
|---|---|
| **ʾÉl** | *MīkhāʾÉl*, *YisřāʾÉl*, *ShəmūʾÉl* |
| **ʾÉl**, quand l'alef est muet | la voyelle : *DāniyyÉʾl*, *YishmāʿÉʾl*, *YəḥèzqÉʾl*, *YizřəʿÈʾl* |
| *Yāh*, *Yāhū* | *NəḥèmYāh*, *YəshaʿYāhū* |
| *Yāh*, *Yāhū*, quand le yod est redoublé | ==les deux== : *ʾÉliYYāhū*, *ḤizqiYYāhū* |
| au début du nom | rien ne change : *Yəhōshuaʿ*, *ʾÈlnāthān* |

Les titres de livres suivent, et ce qui dérive du nom aussi : *YisřəʾÉlī*.

==La finale ne prouve rien== : *ʾAyyāh* est le faucon, *Mōʾăviyyāh* la Moabite.
C'est le sens du nom qui décide, et la fiche le dit.
`scripts/theophoric-exceptions.json` tient les noms que leur finale désignerait à
tort, et ceux dont on ne sait pas ce qu'ils portent ; ces derniers gardent leur
casse, décision de l'auteur du même jour, et leur fiche donne les sens proposés. `scripts/theophoric.py --ecrire` applique
la règle, et la CI refuse un nom resté dans l'ancienne casse.

==Les clés ne changent pas== : le fichier reste `Rafaʾel.md`, et le lien
`[[Rafaʾel|ŘāfāʾÉl]]`.

#### Une fiche de Shem n'est jamais finie

**Quand un livre est écrit, il faut repasser sur les fiches de ses Shemot.**
C'est un chantier récurrent, pas une passe unique, et il faut l'inscrire ici
parce que rien d'autre ne le rappellera.

La raison est dans la nature de la couche. Une fiche d'intraduisible porte un
mot, et un mot ne change pas quand le corpus grandit. Une fiche de **Shem**
porte ==une personne ou un lieu==, et une personne gagne un rôle chaque fois
qu'un nouveau livre la fait paraître.

Le cas de ==Ḥanokh== le montre. Sa fiche repose aujourd'hui sur quatre livres :
*Bereshit* 5 lui donne six versets, le *Sefar Gibbaraya* le montre en fonction —
scribe, médiateur, celui qui prononce le décret —, et l'intro de ce même livre
relève que l'*Igeret Yehudah* le ==cite nommément==. Le jour où *Ḥanokh*
(n° 38) et l'*Igeret Yehudah* (n° 69) seront écrits, la fiche devra être reprise :
le personnage n'aura pas changé, mais ce que le corpus en dit, oui.

**D'où la règle d'écriture :** une fiche de **Shem** se termine en disant ==sur
quoi elle repose et ce qui reste à venir==. Elle ne prétend pas être complète —
elle déclare son assise. Un lecteur qui la touche dans deux ans doit pouvoir
voir qu'elle a été reprise, et pourquoi.

#### Un **Shem** de fonction n'est pas un **Shem** d'identité — 8 septembre 2026

**Décision de l'auteur.** La couche distingue désormais deux choses qu'elle
nommait pareil : un **Shem** qui nomme ==un porteur==, et un **Shem** qui nomme
==un office==.

**Ce qui les sépare, et ce n'est pas une nuance.** Un **naviʾ** et un **malʾakh**
font le même geste — recevoir un **davar** des *shamayim*, le porter sur
l'*eretz*. Ce qui diffère est ==le surplus== : le **naviʾ** ==excède== sa mission,
il a une vie entre deux **devarim**, un **basar** qui vieillit, une souffrance
qui authentifie ce qu'il porte. Le **malʾakh**, lui, ==est== sa mission, et rien
de plus : hors d'elle, il n'y a personne qui subsiste.

Donc un nom de **malʾakh** ne désigne pas quelqu'un. Il ==cristallise une
fonction== que **YHWH** a instituée — et c'est pourquoi ces noms finissent tous
par **ʾEl** et pointent vers lui, jamais vers celui qui les porte.

**Le corpus le dit lui-même.** *Juges* 13:18 : Manoach demande son nom au
**malʾakh**, qui refuse — il est *pele* (*pele* / פֶּלִאי), insondable. Ce n'est pas
une dérobade. ==Il n'a pas de nom d'identité à donner==, parce qu'il n'y a pas
d'identité derrière la fonction. À comparer avec Yaʿaqov qui devient Israel : là,
un **Shem** change ==parce qu'un porteur a changé==.

**Ce que la distinction change, et ce qu'elle ne change pas.**

- ==La marque ne bouge pas.== Un **malʾakh** nommé garde `[[Nom]]` et la terre
  brûlée. L'espace chaud est saturé (voir les ΔE ci-dessus) : une quatrième
  couleur n'y tiendrait pas, et le lecteur a besoin de savoir qu'il peut toucher.
- ==La fiche, elle, doit le déclarer.== Une fiche de **Shem** de fonction dit
  qu'elle nomme ==une charge et non une personne==, et se garde de la
  biographie — il n'y en a pas à écrire. Elle porte ce que la fonction fait, sa
  permanence, et vers quoi le nom pointe.
- ==Le critère est le surplus.== S'il y a quelqu'un entre deux missions, c'est un
  porteur. Sinon, c'est un office.

**Ce que la règle n'a pas tranché.** Les êtres célestes qui se sont nommés
==eux-mêmes== — ceux qui sont tombés — ne sont ni l'un ni l'autre : un nom
retourné vers soi, chez un être constitué pour la transparence. Le
*Sefar Gibbaraya* les fait déjà paraître, et leurs fiches existent. ==À reprendre
quand *Ḥanokh* sera écrit.==

#### Ce qui sépare un Shem d'un intraduisible — 16 décembre 2026

Audit des deux couches, à la demande de l'auteur : *« vérifie s'il y a d'autres
shems qui sont en fait des intras »*, puis l'inverse. Le critère :

> ==Un **shem** nomme quelqu'un ou un lieu ; un intraduisible dit ce qu'est une
> chose.==

- ==Passent à l'intraduisible== : **keruvim** (*« keruvim c'est un intra pas un
  shem »*), **refaʾim** et **moreh**. Ce sont des catégories et des fonctions, et
  le lecteur qui les touche doit apprendre ce qu'elles sont, non qui elles sont.
- ==Restent des Shemot== : *Goyyim* (*Genèse* 14:1), qui nomme là un peuple ou
  un lieu. *Tsevoim* et *Tsevoyim* étaient ==deux fiches pour une seule ville==,
  écrite de deux façons par le texte : elles sont fondues en `Tsevoyim`.
- ==Restent en or, et c'est une décision, non une exception oubliée== : les
  noms divins, qui sont la couche UC0 (§2.8), et le **Sheʾol**. Il garde la
  majuscule d'un lieu et l'or d'un intraduisible : le mot français qui le
  situerait, « enfer », dit autre chose.

#### Ce que la couche ne prend pas

- **Les homographes restent à l'auteur.** `Shem` le fils de Noaḥ est un
  **Shem** ; `**Shem**` l'acte d'existence est un intraduisible. Même mot, deux
  couches. La casse ne les sépare pas — c'est un arbitrage verset par verset.
  `Adam` était ici son jumeau ; il n'en est plus un depuis le 12 septembre 2026,
  le personnage et l'espèce ayant été reconnus comme ==un seul mot== (§2.5).
- **Le niveau 3 ne double pas la marque.** Dans `(*Ḥanokh* / חֲנוֹךְ)`, le nom
  est déjà porté ; on ne le remarque pas.
- **`==…==` garde tout le reste** : les mots que le texte nomme solennellement
  (`==« Jour »==`), et les métadonnées d'apparat (`==premier emploi dans
  l'ONT==`). L'accentuation ne disparaît pas, elle cesse seulement de servir aux
  noms propres.

### 2.11 Les renvois entre ḥuqqot — la quatrième couche

**Décision de l'auteur du 8 septembre 2026.** Une ḥuqqah qui en cite une autre
la ==rend touchable==, et le renvoi porte sa propre couleur.

#### La marque : `((cible|libellé))`

**Décision de l'auteur.** Un renvoi vers une ḥuqqah s'écrit entre ==doubles
parenthèses== :

    La première ḥuqqah — ((l-olam-est-un-regard|L'olam est un regard)) —
    a posé que l'**ʿolam** est ==un rapport de perceptibilité==.

La cible joint, le libellé s'affiche — même convention que `[[…]]`.

**Pourquoi une marque neuve, alors que `[[…]]` existait.** La première rédaction
de cette section proposait de réemployer `[[cible|libellé]]` et de ==distinguer
sur la cible== : une fiche de `lexique/` donnerait un **Shem**, une ḥuqqah un
renvoi. ==C'était faux, et le pipeline le disait déjà.==

`inline.rs` émet tout `[[…]]` en `Shem` ==sans jamais regarder la cible==, et
son commentaire porte la raison :

> le vault porte des renvois vers des porteurs pas encore écrits : ce sont des
> marques de travail à faire, pas des erreurs

Distinguer sur la cible obligerait donc à ==résoudre avant de typer==. Et le
défaut serait exactement celui que ce principe prévient : ==un renvoi vers une
ḥuqqah pas encore écrite sortirait en **Shem**==. Or c'est le cas le plus
fréquent, puisque le corpus s'écrit.

==Une marque se détecte sur place. Une cible demande de savoir ce qui existe.==

**Ce que la marque coûterait, et pourquoi elle ne le coûte pas.** `((…))` n'est
==pas un lien Obsidian== : on ne saute plus d'une ḥuqqah à l'autre depuis
l'éditeur, comme on le fait avec `[[Nom]]` vers une fiche.

==Ce prix n'en est plus un==, et c'est un fait qu'il faut inscrire parce que
rien d'autre ne le dirait. **L'auteur ne lit plus le corpus dans Obsidian** : il
le lit ==dans la liseuse du Mac==, écrite pour cela. Le §2.10 avait retenu
`[[…]]` sur trois faits, dont *« il travaille pour le traducteur : `[[ʾAvraham]]`
devient cliquable dans Obsidian même »*. ==Ce troisième argument a cessé de
peser==, et il ne doit plus être invoqué pour trancher une marque.

Les deux autres tiennent, eux, et suffisent : la marque ==se voit en écrivant==,
et elle n'a ==rien à migrer==.

**Le voisinage est libre, vérifié.** ==Zéro occurrence== de `((…))` dans le
vault. Et la parenthèse simple, que le pipeline emploie pour le niveau 3
`(*translittération* / hébreu)`, ne mord pas : son parseur exige que le contenu
porte de l'==hébreu réel== (`has_hebrew`), ce qu'un renvoi n'a pas.

#### La couleur : un bronze, et pour la première fois la teinte ne traverse pas

    #953D0E   parchemin 6,55:1   clair 7,11:1     teinte  21°
    #D08C43   sombre    6,55:1   mystique 6,93:1  teinte  31°

**Le §2.10 posait que ce qui est commun est la teinte et le nom de la couche, et
que seule la valeur se remesure. ==Cette couche y déroge, et il faut dire
pourquoi.==**

L'auteur voulait un bronze. Le §2.10 l'avait écarté pour les Shemot — ==ΔE 11 de
l'or==, très sous le plancher de 25 —, mais la question se repose autrement pour
une quatrième couche, et elle a été ==remesurée== plutôt que déduite de la
première décision.

Le résultat est ==asymétrique==, et personne ne l'attendait :

- ==de nuit, le bronze passe==. 226 valeurs tiennent les quatre écarts et le
  plancher de 6,5:1. `#D08C43` donne ΔE 31 de l'or, 51 du bordeaux, 25 de la
  terre brûlée, 48 de l'encre ;
- ==de jour, aucune==. Le moins mauvais bronze manque des deux côtés à la fois —
  ΔE 24 pour 25, contraste 6,36 pour 6,5 — et ce n'est déjà plus un bronze.

**La raison est structurelle.** Sur fond clair, il faut être ==sombre== pour
tenir 6,5:1 ; or c'est exactement là que vit la terre brûlée des Shemot. Deux
bruns chauds ne peuvent pas occuper la même case de clarté. Sur fond sombre, il
faut être ==clair==, et l'or y est — mais un bronze plus saturé et plus orangé
s'en écarte assez.

D'où la valeur de jour : `#953D0E`, une ==sienne brûlée== à 21°. C'est ==la
teinte la plus proche du bronze== qui passe sans rien abaisser — dix degrés
d'écart, et tous les écarts confortables : or 38, bordeaux 38, terre 27, encre
56.

**Ce qui a été refusé, et pourquoi le dire compte.** Deux relâchements auraient
laissé passer un vrai bronze de jour, et les deux ont été mesurés :

- ==plancher ΔE ramené à 21== — `#8F4119` passe, mais son écart aux **Shemot**
  tombe à 21. Un nom propre et un renvoi dans le même paragraphe cesseraient de
  se distinguer, ce qui est précisément le défaut que la mesure existe pour
  prévenir ;
- ==contraste ramené au seuil AA de 4,5== — `#A0481C` passe, à 5,62:1 sur
  parchemin. Écarté : c'est le plancher qui sert le plus le lecteur, et le
  projet s'est donné 6,5 délibérément (§2.10).

**Et la valeur se remesure sur chaque fond, comme toujours.** Ces deux-ci sont
mesurées sur les fonds de l'app. Le site a sa propre nuit — une aubergine — et
devra dériver les siennes, ==en gardant les teintes 21° et 31°==, non les hex.

#### La forme : petites capitales, en plus de la couleur

**Décision de l'auteur.** Un renvoi s'affiche en ==petites capitales==, et il
garde sa couleur. ==Les deux, non l'une ou l'autre.==

Une petite capitale est une majuscule ==à la hauteur d'une minuscule== : le mot
n'est ni plus gros ni plus gras, seule sa ==silhouette== change.

    couleur seule        L'olam est un regard
    couleur + forme      L'ᴏʟᴀᴍ ᴇsᴛ ᴜɴ ʀᴇɢᴀʀᴅ

**Pourquoi la forme s'ajoute.** Les trois premières couches ne se séparent que
par la teinte, et c'est ==fragile== : dès que deux couleurs se rapprochent, tout
est perdu d'un coup — c'est exactement ce qui a bloqué le bronze de jour. Une
silhouette distincte fait que le renvoi ==se repère même sans distinguer sa
teinte==, sur un écran fatigué ou en lumière forte.

==La couleur ne devient pas facultative pour autant.== Elle reste ce qui dit au
lecteur que le mot est ==touchable==, comme dans les trois autres couches, et
les valeurs mesurées ci-dessus tiennent inchangées. La forme est ==un renfort,
non un remplacement==, et le plancher ΔE de 25 n'est pas relâché.

**Ce que la couche gagne d'être différente en nature.** Un renvoi ne pointe pas
vers un mot du texte — il pointe vers ==un autre énoncé==. Qu'il ne se
distingue pas seulement par la nuance mais par la ==forme== dit cette différence
d'espèce, là où l'or, le bordeaux et la terre brûlée désignent tous trois
quelque chose ==dans== la phrase.

**Deux points de rendu, pour la liseuse.**

- ==Employer `small-caps` et non `all-small-caps`==. Le premier abaisse les
  minuscules et ==garde les capitales existantes== — `L'ᴏʟᴀᴍ` plutôt que
  `ʟ'ᴏʟᴀᴍ`. Une capitale initiale conservée aide à lire, et la casse du titre
  reste vraie.
- ==Vérifier que la police porte de vraies petites capitales.== Sans elles, le
  moteur les ==simule== en rétrécissant des majuscules — le résultat est plus
  gras que le texte autour, plus étroit, et il trahit ce que la forme cherchait :
  un mot de même poids, de silhouette différente. Si la police du corps n'en a
  pas, ==il vaut mieux renoncer à la forme que la simuler==.

#### Ce que la couche attend encore

==Elle n'est pas rendue.== Le pipeline ne connaît pas encore `((…))`, et il
faut deux choses : un cas dans `inline.rs`, ==testé avant celui du niveau 3== ou
après lui indifféremment puisque `has_hebrew` les sépare, et un nœud dans
`schema.rs` — lequel fera ==rougir la compilation== des liseuses, qui devront le
rendre. C'est le bon sens de la dépendance : un type neuf prévient, un fichier
neuf non.

En attendant, ==ne pas écrire de renvois==. Le pipeline les laisserait tels
quels, et le lecteur verrait les parenthèses. Les six ḥuqqot nomment donc les
autres en toutes lettres, sans marque — ==c'est délibéré==, et cela se reprendra
quand l'émission saura les lire.


### 2.12 Comment se prononce ce qui est écrit

La translittération donne ==les lettres==, et l'auteur a demandé le 8 septembre
2026 que chaque fiche dise aussi ==les gestes==. La feuille que le lecteur reçoit
est `lexique/prononciation.md` ; ce qui suit dit d'où viennent ses choix.

**Refaite le 23 décembre 2026**, sur une demande de l'auteur : l'explication qu'il
avait reçue ailleurs de **řūaḥ** — la buée sur la vitre, le *a* que la bouche
laisse passer en s'ouvrant — se comprenait mieux que la nôtre, et la règle
d'accent des fiches était fausse.

| son | valeur retenue | d'où elle vient |
|---|---|---|
| `ř` | roulé du bout de la langue | ==la valeur ancienne, non un choix de l'ONT== : la comparaison des langues sémitiques la donne, et la Septante redouble encore le resh (*Sarra*, *Gomorra*). Le resh uvulaire est plus tardif ; Tibériade avait les deux (KB-0076) |
| `ḥ` | souffle pharyngal, [ħ], ==sans raclement== | le ح arabe ; la lecture yéménite. Nos fiches disaient « souffle raclé », et c'était faux |
| `ʿ` | le même endroit, avec la voix | le ع arabe |
| `th` | [θ], celui de *think* | le tav sans dagesh de Tibériade |
| `w` | [w] | la valeur ancienne, attestée par le grec et le latin (KB-0075). Tibériade disait [v] |
| `v` | [v] | le bet sans dagesh de Tibériade (KB-0074) |
| `ā` | [a] | le qamets des transcriptions grecques (Khan, p. 253). Tibériade disait [ɔ], un *o* ouvert (p. 244) |
| `ə` | un *e* très bref | les transcriptions grecques et latines (Khan, p. 306-307). Tibériade disait [a] (p. 305) |
| `ts` | [ts] | la lecture d'aujourd'hui. Tibériade disait un *s* épais, le ص de l'arabe (Khan, p. 220) |

**La feuille part de zéro et vise la voix haute** — demande de l'auteur du
23 décembre 2026, au soir : après l'avoir lue, n'importe qui doit pouvoir prononcer
l'hébreu, et sa longueur n'est pas un problème. Chaque son y a son geste, un exercice
et un mot ; neuf mots et trois versets y sont décomposés. Un titre `### signe — lettre`
devient une tuile dans l'app : garder cette forme, un seul mot hébreu après le tiret.

**Quatre règles pour le lecteur trouvent la syllabe appuyée 88 fois sur 100**, mesuré
sur 212 841 mots d'au moins deux syllabes : *-ayim* ; *è-è*, *é-è*, *o-è* suivis d'une
consonne ; *-èkhā*, *-èhā*, *-énū*, *-āhū* ; sinon la dernière. Les trois premières ne se
trompent presque jamais ; la quatrième tient à 91 % après une consonne et à 78 % après
une voyelle.

**L'accent se lit, il ne se déduit pas.** Mesuré sur tout le témoin
(`sources/he-wlc`) le 23 décembre 2026 : 75,1 % des mots ont l'accent sur la
dernière syllabe, 24,8 % sur l'avant-dernière. Quand le témoin ne porte pas la
forme exacte, `prononciations.py` retient la dernière syllabe, sauf pour un
ségolé — *kèlaḥ*, *gèthèř* —, et il le signale.

### 2.13 Les citations — « *…* »

**Décision de l'auteur du 16 décembre 2026** : *« toutes les quotes je les veux
avec des « », c'est bizarre d'avoir juste une indente »*, puis *« ajoute aussi
l'italique du coup »*. Le retrait seul ne suffit pas à dire qu'on cite.

- **Toute citation s'écrit en italique dans ses guillemets** : « *…* ». Cela
  vaut pour un verset en français ou en translittération, et pour un texte cité
  (Josèphe, un traité, une parole rapportée). Une citation en retrait (`>`)
  prend ses guillemets aussi.
- **La ligne hébraïque d'un verset reste hors des guillemets** : elle est le
  témoin, la ligne française est la citation.
- **Dans une citation en italique, ce qui était en italique repasse en
  romain** : *des* keruvim *portaient le char*. Un intraduisible garde son
  balisage, `**…**`, qui le rend touchable, et un **shem** garde le sien,
  `[[…]]`.
- **Une citation qui en contient une autre** : « … “ … ” … ».
- **Une citation qui commence par un shem garde `[[…]]` avant l'italique** :
  « [[ʾAvraham]] *votre père…* », et non « *[[ʾAvraham]]…* ». Pour le
  pipeline, `*[` ouvre une glose : la seconde forme rend des marqueurs
  déséquilibrés. Relevé le 16 décembre 2026 en appliquant cette règle.
- **L'espace à l'intérieur des « » est insécable** (U+00A0), pour que le
  guillemet ne reste jamais seul en bout de ligne.
- **Une mise en avant qui ne cite personne garde son retrait, sans
  guillemets** : c'est la phrase que le texte veut faire voir, non la parole
  d'un autre. Décision de l'auteur du même jour : « Les laisser ».

Le corps d'une **parashah** n'est pas concerné : c'est la traduction elle-même,
non une citation. Les paroles rapportées *dans* le récit gardent les « » qu'elles
ont déjà, sans italique.

---

## 3. TERMINOLOGIE FIXÉE — GLOSSAIRE COMPLET

Ce glossaire est **immuable**. Chaque terme hébreu a sa traduction française fixe pour tout l'ONT. Ne jamais dévier de ces choix sans décision explicite de l'auteur.

### 3.1 Verbes fondamentaux

| Terme hébreu | Translittération | Traduction ONT | Ce qu'il signifie |
|---|---|---|---|
| בָּרָא | *baraʾ* | orchestrer | Inaugurer dans l'existence fonctionnelle. À cette forme (le qal), le sujet est toujours Elohim, et aucune matière première n'est mentionnée. « Inaugurer dans la fonction » est la lecture de John Walton, que l'ONT suit et que d'autres contestent. |
| עָשָׂה | *ʿasah* | mettre en place / accomplir | Réaliser concrètement. Dimension structurelle de la parole divine. |
| יָצַר | *yatsar* | façonner | Verbe du potier. Acte matériel et artisanal. Une matière est souvent nommée (*Genèse* 2:7, 2:19), pas toujours : la lumière (*Ésaïe* 45:7), l'œil (*Psaumes* 94:9). |
| אָמַר | *ʾamar/wa-yoʾmer* | formuler | Parole performative — qui en s'énonçant accomplit ce qu'elle énonce. |
| דִּבֶּר | *dibber/wa-yedabber* | parla | De la même racine que **davar**. Communication relationnelle directe, adressée à quelqu'un. Non pas la parole cosmique performative de *wayomer* — la parole dans sa dimension d'adresse personnelle. Rendu "parla" pour maintenir la distinction avec "formula" (*wayomer*). |
| רָאָה | *raʾah/wa-yarʾ* | examiner | Regard évaluateur du maître d'œuvre — inspection fonctionnelle. |
| בָּדַל | *badal/wa-yavdel* | distinguer | Séparer, différencier. Même racine que la *havdalah* juive. |
| קָרָא | *qaraʾ/wa-yiqraʾ* | nommer | Acte souverain — faire entrer dans l'existence fonctionnelle. |
| נָתַן | *natan/wa-yitten* | installer / attribuer | Donner, placer, attribuer. Acte de placement précis et intentionnel. |
| בָּרַךְ | *barakh/wa-yevarekh* | doter | Transmission d'une capacité fonctionnelle active. Jamais "bénir". |
| קָדַשׁ | *qadash/wa-yeqaddesh* | consacrer | Mettre à part fonctionnellement, séparer pour le domaine divin. |
| שָׁבַת | *shavat/wa-yishbot* | marquer une cessation | Cesser souverainement parce que l'œuvre est accomplie. Pas "se reposer". |
| כָּלָה | *kalah/wa-yekhullu* | **kālāh** | Intraduisible depuis le 12 septembre 2026 — la puce du §2.5 porte l'entrée. Le rendu « atteindre leur plénitude » est retiré : il choisissait ==l'un des deux sens== que l'hébreu tient ensemble. Le même verbe mène les Cieux et la Terre à leur terme en *Genèse* 2:1 et mène un peuple au sien ; le français doit trancher entre ==achever== et ==anéantir==, et l'hébreu ne tranche pas. Même précédent que **ḥataʾ** le 25 août. |
| רָדָה | *radah* | gouverner | Gouvernance d'un représentant royal — autorité déléguée. |
| כָּבַשׁ | *kavash* | prendre en charge | Prise en charge responsable d'un territoire. Pas "exploiter". |
| מָשַׁל | *mashal* | gouverner | Gouvernance fonctionnelle sur un domaine temporel. |
| עָבַד | *ʿavad* | servir | Service sacerdotal — les lévites *avad* le Tabernacle, les prêtres *avad* le Temple. L'adam dans le Jardin est un prêtre, pas un agriculteur. |
| בָּנָה | *banah* | édifia | Bâtir, construire — terme de l'architecte. Distinct de *yatsar* (potier). La femme est érigée comme on construit un temple ou une ville. |
| חָטָא | *ḥataʾ* | **ḥātāʾ** | Intraduisible — ==le premier verbe intraduisible de l'ONT==, décision de l'auteur du 25 août 2026. L'acte de rater sa cible, de manquer sa marque : le tireur qui vise et dont la flèche passe à côté, l'homme qui marche et dont le pied ne trouve pas la pierre. Non « dévier », qui suppose une route dont on s'écarte — l'hébreu ne connaît pas la route, il connaît ==la cible==. Et surtout non « pécher » : le français a reçu ce mot chargé de faute morale, alors que **ḥataʾ** dit d'abord un ==manque d'ajustement==, un geste qui n'atteint pas ce à quoi il était destiné. Distinct de **raʿ**, qui est l'état dysfonctionnel : **ḥataʾ** est ==l'acte==, **raʿ** est ==l'état==. Les formes nominales suivent — **ḥattaʾt**, **ḥataʾah**, **ḥattaʾim**. Laissé en hébreu. |
| הָלַךְ | *halakh* | marcher | Se mouvoir, aller. Au ==hitpael== — *hithalekh* — il prend le sens d'==une marche partagée==, un aller-avec dans la durée : c'est la forme employée pour Ḥanokh et pour Noaḥ. Le simple *halakh* dit le déplacement, le *hithalekh* dit ==la compagnie==. |
| מוּת | *mut* | mourir | Cesser de vivre. ==Non l'anéantissement== : le mort descend au **Sheʾol**, où il demeure dans le silence et l'attente. L'infinitif absolu redoublé — *mot tamut* (§4.16) — n'ajoute pas d'intensité mais ==la certitude== : mourir est ce que l'acte est. |
| יָדַע | *yadaʿ* | connaître | ==Connaître par participation==, en étant engagé dans ce qu'on connaît — d'où son emploi pour l'union conjugale en *Genèse* 4:1, qui n'est pas un euphémisme mais le sens plein. Donne la **daʿat**. Non « savoir », qui pose un regard extérieur. |
| שִׂים | *sim* | poser / placer | Déposer en un lieu assigné. ==Un geste de dépôt, non de construction== : ce qui est *sim* est mis à son poste. Distinct de *natan*, qui attribue, et de *banah*, qui édifie. |
| אָכַל | *ʾakhal* | manger | Consommer. ==Le verbe de l'interdit du Jardin==, repris tel quel quand l'acte advient (*Genèse* 3:6) — le corpus ne change pas de mot pour dire que ce qui était défendu a eu lieu. Donne *okhlah*, la nourriture. |

### 3.2 Noms et concepts fondamentaux

| Terme hébreu | Translittération | Traduction ONT | Ce qu'il signifie |
|---|---|---|---|
| אֱלֹהִים | *ʾElohim* | **ʾĔlohīm** | Laissé en hébreu — intraduisible sans perte. Pluriel hébreu avec accord grammatical singulier. Même traitement que Ruaḥ, Nefesh, Neshamah. |
| אוֹר | *ʾor* | Lumière | Non pas la lumière physique — l'Ordre lui-même. Ce qui rend toute distinction possible. |
| חֹשֶׁךְ | *ḥoshekh* | Ténèbres | L'absence de toute lumière — donc l'impossibilité de distinguer quoi que ce soit. |
| תֹהוּ וָבֹהוּ | *tohu wa-vohu* | sans ordre ni fonction ni habitant | Un espace non nommé, non délimité, non assigné — présent matériellement mais inexistant fonctionnellement. |
| תְהוֹם | *tehom* | eaux primordiales | L'océan sans fond, sans limite, sans bord — les eaux d'avant toute ordination. Apparenté à Tiamat. |
| רוּחַ | *ruaḥ* | **Řūaḥ** | Intraduisible : souffle, vent, esprit — trois dimensions inséparables. Toujours laissé en hébreu. |
| רָקִיעַ | *raqiaʿ* | Voûte | Surface délimitante tendue entre les eaux d'en haut et d'en bas. |
| שָׁמַיִם | *shamayim* | **shāmayim** | Intraduisible depuis le 12 septembre 2026 — la puce du §2.5 porte l'entrée. Le rendu « Cieux » est retiré : le français impose un pluriel de majesté là où l'hébreu n'a ==pas de singulier du tout==, et il traîne l'idée d'une destination après la mort que le §4.7 filtre. |
| אֶרֶץ | *ʾeretz* | **ʾèřèts** | Intraduisible depuis le 12 septembre 2026 — la puce du §2.5 porte l'entrée. Le rendu « Terre » est retiré : il faisait choisir à chaque verset entre ==le pays d'un peuple== et ==l'étendue sous les Cieux==, que l'hébreu dit d'un seul mot. |
| אֲדָמָה | *ʾadamah* | **ʾădāmāh** | Intraduisible depuis le 12 septembre 2026 — la puce du §2.5 porte l'entrée. Le rendu « sol concret » était juste et ==perdait la parenté avec **ʾadam**==, que l'hébreu écrit dans les lettres. |
| אָדָם | *ʾadam* | **ʾādām** | Intraduisible, ==partout et sans critère d'ère== depuis le 28 septembre 2026. Le rendu « l'Être façonné du sol », qui valait pour *Bereshit* 1-7 et pour tout récit antédiluvien, est ==retiré== : la puce du §2.5 porte les deux motifs. ==Le personnage et l'espèce sont le même mot== — décision du 12 septembre 2026 —, et ce qui les départage est ==l'article que l'hébreu écrit lui-même==, non la casse du français : `**ʾAdam**` nu, `l'**ʾAdam**` quand l'article est du français, `**ha-ʾAdam**` quand le verset porte le `ha-`. ==Deux passes ont été faites puis défaites avant celle-ci== : l'une unifiait sur la minuscule ==au motif qu'elle n'affirmait rien==, ce qui est faux ; l'autre gardait la périphrase ==au motif qu'elle montrait l'étymologie==, ce qui était vrai avant que *ʾadamah* devienne intraduisible et ne l'est plus. Le §4.11 porte la clause sur les formes que le français force. |
| אִשָּׁה / אִישׁ | *ʾishshah* / *ʾish* | **ʾIshshāh** / **ʾĪsh** | Intraduisible. Non pas "femme/homme" au sens social. L'ishah est édifiée (banah) pour faire face à l'ish — "os de mes os, chair de ma chair." Le lien ish/ishah est une alliance de l'être même. *Ishto* = sa ishah (forme possessive). *Eshet* = ishah de (forme construite). *Neshei* = pluriel construit. Laissé en hébreu comme Ruaḥ et Nefesh. ==RÈGLE ABSOLUE — accord du possessif : toujours "ta/sa/ma ishah", jamais "ton/son/mon ishah" même devant voyelle. Le hiatus est délibéré — il rend le genre féminin visible. Erreur récurrente à ne jamais reproduire.== |
| נֶפֶשׁ | *nefesh* | **Nèfèsh** | Intraduisible. Non pas "l'âme" grecque — le principe vital concret et incarné. Toujours laissé en hébreu. |
| צֶלֶם | *tselem* | représentant fonctionnel | Une image, une statue. Les rois d'Assyrie nommaient *ṣalmu* leurs statues, et l'on disait du roi, parfois d'un prêtre, qu'il était l'image d'un dieu : l'ONT lit le verset avec cette image. Le mot peut aussi dire une ressemblance (*Genèse* 5:3). |
| דְּמוּת | *demut* | modelé sur | Conformité au caractère et à la manière d'être d'Elohim. Renforce *tselem*. |
| שֵׁם | *shem* | **Shém** | Intraduisible. Non pas "le nom" au sens français — l'acte d'existence fonctionnelle lui-même. Nommer c'est faire entrer dans l'ordre. Laisser en hébreu comme Ruaḥ et Nefesh. |
| טוֹב | *tov* | **tōv** | Intraduisible. Non pas "beau" ou "moralement bien" : ce qui est pleinement ajusté à sa destination dans l'ordre cosmique, ce qui accomplit sa fonction. Opposé : **raʿ**. |
| טוֹב מְאֹד | *tov meʾod* | **tōv məʾod** | Intraduisible. **tov** + *meʾod* (l'intensificateur de plénitude totale). Utilisé une seule fois dans Bereshit 1 — pour le cosmos entier dans sa totalité intégrée. |
| רַע | *raʿ* | **řaʿ** | Intraduisible. Opposé fonctionnel de **tov** — ce qui rate sa destination, ce qui s'écarte de l'ordre cosmique. Non pas "le Mal" au sens moral grec. Formes : *ra* (adjectif/nom), *raʿat* (construit : "le ra de"), *raʿim* (pluriel). |
| מְלַאכָה | *melaʾkhah* | œuvre architecturale | Travail qualifié de l'architecte. Même mot pour la construction du Tabernacle. |
| קָדוֹשׁ | *qadosh* | consacré / sacré | Mis à part fonctionnellement pour le domaine divin. Non pas "moralement pur". |
| נָבִיא | *naviʾ* | **nāvīʾ** | Intraduisible. Celui que **YHWH** envoie porter son **davar** dans le temps visible. De la racine *nava* — être appelé, porter la parole d'un autre. Non « prophète » au sens que le français a pris : un devin, quelqu'un qui annonce l'avenir. Le **naviʾ** annonce parfois, mais ce n'est pas sa fonction — sa fonction est de ==lire l'alliance dans l'histoire== et de prononcer le **mishpat** sur ce qu'il y voit : où le peuple, le roi, le Temple sont alignés ou désalignés. Il regarde le présent avant le futur. Sa réalité fonctionnelle est celle du **shaliaḥ**, l'envoyé : le grec les a décomposés en fonctions distinctes (§2.6, note terminologique), l'hébreu n'en connaît qu'une. Pluriel **neviʾim** — d'où *Gevurot ha-Neviʾim*, nom ONT du n° 44 : les **gevurot** de **YHWH** accomplies *à travers* ses **neviʾim**, où **YHWH** est le sujet et le **naviʾ** l'instrument. Laissé en hébreu. |
| קֹדֶשׁ | *qodesh* | **qodèsh** | Intraduisible. La forme nominale de **qadosh** : non pas la qualité d'être pur, mais ==l'état d'être mis à part pour un office==. De la racine *qadash* — séparer, réserver. Un ustensile devient **qodesh** quand il cesse d'être disponible pour l'usage ordinaire ; un temps devient **qodesh** quand il est retiré du compte des jours utiles. Rien n'est **qodesh** par nature : tout l'est par assignation. Le mot appartient donc à la même famille d'opérations que **binah** — séparer entre —, et c'est ce qui le rend intraduisible : « sainteté » en français nomme une perfection morale, là où l'hébreu nomme une ==mise à part fonctionnelle==. Laissé en hébreu. |
| רוּחַ הַקֹּדֶשׁ | *Ruaḥ ha-Qodesh* | **Řūaḥ ha-Qodèsh** | Intraduisible. La **Ruaḥ** en tant qu'elle ==met à part== — non « le Saint-Esprit » (formule chargée de dix-sept siècles de dogmatique trinitaire, §4.7), non « souffle sacré » (qui en ferait une qualité au lieu d'une opération). L'article *ha-* porte tout le sens : ce n'est pas une **Ruaḥ** parmi d'autres, c'est ==la== **Ruaḥ**, celle de **YHWH**, désignée par ce qu'elle fait — elle sépare, assigne, consacre à un office. C'est la même **Ruaḥ** qui repose sur le roi promis en *Ésaïe* 11:2 et qui y porte les six capacités : **ḥokhmah**, **binah**, **ʿetsah**, **gevurah**, **daʿat** et **yirʾat YHWH**. Formes attestées dans le corpus hébreu : *Psaumes* 51:13, *Ésaïe* 63:10-11. Traitement définitif réservé à son locus. Laissée en hébreu. |
| בְּרִית | *berit* | **bəřīth** | Structure fonctionnelle d'engagement. Développé en Bereshit 8 : ici unilatérale — Elohim seul s'engage, Noaḥ n'est pas invité à promettre. Non pas un contrat bilatéral mais une déclaration souveraine de fidélité permanente. Meqim (qum : faire se tenir) y remplace karat (couper), qui reste la tournure ordinaire (*Genèse* 15:18) — l'alliance se tient debout par la parole d'Elohim seul. |
| נְשָׁמָה | *neshamah* | **Nəshāmāh** | Intraduisible. Le souffle qu'**ʾElohim** insuffle dans les narines de l'**ʾAdam** — *wayipaḥ beʾapaw nishmat ḥayim*. À ne pas confondre avec la **Ruaḥ**, qui est aussi le vent et l'esprit, ni avec le **Nefesh**, que les animaux ont également. La **Neshamah** est ==ce qui est donné de bouche à narines==, dans un geste que le récit ne montre pour aucune autre créature. ==Le mot, lui, vaut aussi pour les bêtes== (*Genèse* 7:22) : c'est le geste qui est propre à l'**ʾAdam**, non le souffle. Non « l'âme » (catégorie grecque : une part détachable qui survit au corps). Premier emploi *Genèse* 2:7. Laissée en hébreu. |
| אֱמוּנָה | *ʾemunah* | **ʾĕmūnāh** | Intraduisible. De *aman* (אָמַן) — être ferme, porter, tenir bon ; le mot dont vient *amen*. ==Ce sur quoi on peut poser son poids.== Non « la foi » au sens d'une opinion tenue pour vraie : l'**ʾemunah** n'est pas un contenu de croyance mais ==une posture d'appui==. Le verbe est un hiphil — *heʾemin*, traiter comme ferme, s'appuyer sur —, que l'ONT rend **ʾemuna** (sans h, délibéré). Même logique fonctionnelle que **teshuvah** et **yirʾah** : une manière de se tenir, non un sentiment. Premier emploi *Genèse* 15:6. Laissée en hébreu. |
| צַדִּיק | *tsaddiq* | **tsaddīq** | Intraduisible. Forme adjectivale de **tsedeq** : ==celui qui est ajusté à l'ordre juste==. Non « le juste » au sens moral — la **tsedaqah** n'est pas une vertu de caractère mais ==une conformité structurelle==, et le corpus le montre en appelant **tsaddiq** un Noaḥ qui finira ivre sous sa tente. Opposé fonctionnel : **rashaʿ**, celui qui est de travers. La paire est constitutive du droit divin hébraïque. Pluriel **tsaddiqim**. Premier emploi *Genèse* 6:9. Laissé en hébreu. |
| צְדָקָה | *tsedaqah* | **tsədāqāh** | Intraduisible. Forme nominale de **tsedeq** : ==l'état ou l'acte d'être ajusté à l'ordre==. Jamais « justice » (*dikaiosunē*, catégorie grecque) ni « justification » (catégorie théologique tardive) — deux rendus que toutes les traductions existantes emploient et que l'ONT refuse. Inséparable du **mishpat** : *tsedaqah umishpat*, l'ordre-juste et le jugement-juste, sont le couple du droit divin. C'est elle qui est ==comptée== à Avraham en *Genèse* 15:6, non gagnée par lui. Premier emploi *Genèse* 15:6. Laissée en hébreu. |
| מַבּוּל | *mabbul* | **mabbūl** | Intraduisible. Le terme technique des eaux de *Bereshit* 6-9, et de nulle part ailleurs dans la Torah — le corpus ne l'emploie pour aucune autre inondation. Non « le déluge » (mot latin banalisé, appliqué à toute crue) : le **mabbul** est ==une dé-création temporaire==, le retour des eaux d'en haut et d'en bas sur un monde dont les écluses se rouvrent. Ce que *Bereshit* 1 avait séparé se remêle, puis la **Ruaḥ** repasse sur les eaux comme au commencement. Premier emploi *Genèse* 6:17. Laissé en hébreu. |
| חֶסֶד | *ḥesed* | **ḥèsèd** | Intraduisible. La fidélité loyale envers celui à qui l'on est lié — par une **berit**, la famille, l'amitié, un serment : tenir parole et agir pour son bien, dans la durée. Non pas "bonté" (trop faible — rate la loyauté engagée), ni "grâce" (catégorie théologique tardive de la faveur imméritée — importée, §4.7), ni "miséricorde" (le **ḥesed** est *dû* à l'intérieur d'un lien, non simple pitié). S'étend de la fidélité de **YHWH** envers les siens (*ḥasdo* — qui « dure **le-ʿolam** », *Tehilim* 136) jusqu'à la loyauté entre humains liés (Ruth envers Naomi). Premier emploi en *Genèse* 19:19 — le **ḥesed** qui garde le **Nefesh** de Lot. Même logique relationnelle qu'**ʾemunah** : une posture de fidélité, non un sentiment. Traitement définitif (plus ample) réservé à son locus central — *Exode* 34:6-7 (*rav ḥesed*) et *Ruth*. Laissé en hébreu. |
| שָׁלוֹם | *shalom* | **shālōm** | Intraduisible depuis le 26 septembre 2026. ==L'état d'une chose à qui l'on a rendu ce qui lui manquait== — non « la paix », qui nomme ==une absence== quand l'hébreu nomme ==une complétude==. La racine ש־ל־ם dit ==être entier, sans manque==, et elle donne au piel *shillem*, ==restituer== (`7999 a`, 89 emplois à cette forme) : un mot ==de droit==, celui de *shalem yeshallem*, *Shemot* 22:5. ==C'est la morphologie qui tranche, non le contexte== — le mot porte la réparation dans sa racine. Employé comme question à qui revient — *ha-**shalom** lekha ?* —, il demande ==si le compte est complet==, non si l'on va bien. À distinguer de **kalah**, qui est ==le terme atteint== d'un processus, là où le **shalom** est ==le manque comblé== d'un état. ==237 emplois==, sans lettre augmentée. Ne pas confondre avec le **Shem** *Avshalom*. Laissé en hébreu. |
| עוֹלָם | *ʿolam* | **ʿōlām** | Intraduisible. L'ONT l'entend depuis *ʿalam*, être caché — une origine discutée, à donner comme telle : la limite temporelle que le regard humain ne peut pas discerner — l'horizon qui se dérobe. Non pas l'éternité abstraite des Grecs (*aeternitas*), mais ce qui est au-delà du visible. ==Règle de rendu en corps de texte : translittérer le construit en entier.== *Berit olam* → **berit-ʿolam**. *Achuzat olam* → **ʾaḥuzzat-ʿolam**. *Ledorot olam* → **le-dorot-ʿolam**. *Ad-olam* → **ʿad-ʿolam**. *Leʿolam* → **le-ʿolam**. *Meʿolam* → **me-ʿolam**. Premier emploi *Genèse* 3:22 (*weḥai leʿolam*). |
| פָּנִים | *panim* | face | Non pas une surface neutre — une surface orientée vers, en relation avec. |
| מוֹעֵד | *moʿed* | temps fixé | Le rendez-vous sacré, l'assemblée convoquée. Non pas "saison". |
| חַטָּאת | *ḥattaʾt* | **ḥattāʾth** | Intraduisible. Forme nominale de **ḥataʾ** — le manquement lui-même, devenu une chose qu'on peut nommer. Personnifié en *Genèse* 4:7 comme une bête tapie à l'entrée, couchée et guettant : la **ḥattaʾt** n'y est pas une abstraction morale mais ==une présence qui attend==. Jamais « le péché » (catégorie morale grecque, qui déplace le mot du manquement vers la culpabilité). Formes : **ḥattaʾt**, **ḥataʾah** (*Exode* 34:7, *Ésaïe* 5:18), **ḥattaʾim** (le pluriel adjectival, *Genèse* 13:13). ==Attention à la finale== : חַטָּאת se termine par un ==tav==, donc **ḥattaʾt** — le corpus a longtemps écrit « chattah », qui est l'habit de l'autre mot, חַטָּאָה, finale en ==he==. Les deux existent en hébreu biblique, et la seconde n'y paraît que deux fois. *Genèse* 18:20, que cette case citait pour elle, porte *ḥattaʾtam* : **ḥattaʾt**, comme en 4:7. Corrigé le 28 août, puis le 23 décembre 2026. Laissée en hébreu. |
| מִנְחָה | *minḥah* | tribut | Geste du vassal vers son suzerain — non pas encore un terme sacrificiel technique. Apporter un tribut c'est reconnaître une autorité supérieure. |
| אָרוּר | *ʾarur* | frappé de dysfonctionnement | Opposé de *barakh* (doter) — non pas l'absence de dotation, mais sa perversion. La dotation demeure mais devient dysfonctionnelle. Le serpent continue de se mouvoir, l'adamah continue de produire, Qayin continue de vivre : mais tout cela est atteint dans sa fonction. |
| קַלֵּל | *qallel* | retirer de sa kāvōd | De *qalal* — alléger, réduire le poids fonctionnel. Non pas supprimer totalement : l'adamah conserve de la kavod après *Bereshit* 3, elle fonctionne encore. *Qallel* allège — il ne vide pas. Opposé exact de *barakh* (doter, alourdir de capacité). Première occurrence *Genèse* 8:21 — YHWH promet de ne plus en retirer davantage. |
| כָּבוֹד | *kavod* | **kāvōd** | Intraduisible. De *kaved* (כָּבֵד) — être lourd, peser. La pesanteur fonctionnelle d'une réalité dans l'ordre cosmique : sa substance, son poids d'existence, sa densité dans l'ordre divin. Opposé de *qalal* (légèreté, vide). S'étend de la kavod d'une réalité créée jusqu'à la kavod de YHWH lui-même — la même racine, la même logique de pesanteur fonctionnelle. Laissé en hébreu. |
| חָכְמָה | *ḥokhmah* | **ḥokhmāh** | Intraduisible. La compétence qui fait aboutir. Non « sagesse » — la sagesse grecque contemple, la **ḥokhmah** *opère* : elle est ce dont Betsalel est rempli pour bâtir le Mishkan (*Exode* 31:3), ce qu'ont le tisserand, le marin, le forgeron. Savoir-faire qui ajuste une chose à sa destination — l'opération dont **tov** est le résultat constaté. Première des six ==ruachim== de *Ésaïe* 11:2, appariée à **binah**. Laissée en hébreu. |
| בִּינָה | *binah* | **bīnāh** | Intraduisible. Le discernement qui ==sépare entre==. De *bin* (בִּין), apparenté à *bein* (בֵּין) — « entre ». Non « intelligence » ni « compréhension » : la **binah** ne saisit pas un contenu, elle trace une frontière — le geste même par lequel **ʾElohim** sépare la lumière de l'obscurité en *Bereshit* 1. Elle est à la **ḥokhmah** ce que distinguer est à réussir. Deuxième des six ==ruachim== de *Ésaïe* 11:2. Laissée en hébreu. |
| עֵצָה | *ʿetsah* | **ʿétsāh** | Intraduisible. Le dessein arrêté. De *yaʿats* (יָעַץ) — délibérer, résoudre. Non « conseil » au sens d'un avis qu'on donne et qu'on peut écarter : l'**ʿetsah** est le plan qu'on a *résolu* de tenir, et qui engage celui qui l'a formé. Terme du Conseil Divin, où l'**ʿetsah** de **YHWH** se forme et tient. Troisième des six ==ruachim== de *Ésaïe* 11:2, appariée à **gevurah** — le dessein et le pouvoir de l'accomplir. Laissée en hébreu. |
| גְּבוּרָה | *gevurah* | **gəvūřāh** | Intraduisible. La capacité d'accomplir. De *gabar* (גָּבַר) — l'emporter, prévaloir ; même racine que **gibbor**, et la distinction est le cœur de l'entrée : le **gibbor** est *celui qui pèse*, la **gevurah** est *le pouvoir de faire aboutir*. Non « force » (physique) ni « puissance » (domination) : la **gevurah** ne se mesure pas à ce qu'elle écrase mais à ce qu'elle mène à terme. Pluriel **gevurot** — les actes où elle se manifeste, d'où *Gevurot ha-Neviʾim*, nom ONT du n° 44 (§2.6). Quatrième des six ==ruachim== de *Ésaïe* 11:2. Laissée en hébreu. |
| דַּעַת | *daʿat* | **daʿath** | Intraduisible. Le connaître par participation. De *yada* (יָדַע) — connaître en étant engagé dans ce que l'on connaît. Non « connaissance » : le savoir français est un regard *extérieur* posé sur un objet, la **daʿat** suppose d'être ==à l'intérieur==. D'où son emploi pour l'union conjugale en *Genèse* 4:1, qui n'est pas un euphémisme mais le sens plein. C'est la **daʿat** de l'arbre — *etz hadaʿat tov vara*, *Genèse* 2:9 — et ce que l'arbre propose n'est pas un contenu de plus, c'est une *modalité* : juger l'ordre depuis le dehors au lieu d'y participer. Cinquième des six ==ruachim== de *Ésaïe* 11:2. Laissée en hébreu. |
| יִרְאָה | *yirʾah* | **yiřʾāh** | Intraduisible. La reconnaissance de sa place devant ce qui dépasse. De *yare* (יָרֵא). Le mot part de la peur, et l'ONT y lit surtout une ==posture==, celle qui se tient au rang qui est le sien devant **YHWH** ; même logique fonctionnelle qu'**ʾemunah** et **teshuvah**, qui ne sont pas non plus des sentiments. Forme construite **yirʾat YHWH**. Sixième des six ==ruachim== de *Ésaïe* 11:2 — et *Ésaïe* 11:3 les scelle par un jeu de racines que toute traduction perd : *vahariḥo* (וַהֲרִיחוֹ), « il respirera », vient de רו״ח, les consonnes mêmes de **ruaḥ**. Les six capacités se referment sur le souffle qui les portait. Laissée en hébreu. |
| טָהוֹר / לֹא טָהוֹר | *tahor* / *loʾ tahor* | **tāhōř** / **loʾ tāhōř** | Intraduisible. Non pas "pur/impur" au sens moral ou hygiénique — pureté fonctionnelle rituelle : ce qui peut entrer en contact avec le domaine sacré sans le perturber, et ce qui ne le peut pas. Première occurrence en *Genèse* 7:2 — catégorie déjà opératoire avant le Sinai. Laissé en hébreu dans le corps du texte, expliqué dans les gloses. |
| עֹלָה | *ʿolah* | **ʿolāh** | Intraduisible. De *alah* (עָלָה) — monter, s'élever. L'offrande qui monte vers Elohim dans la fumée. Jamais "holocauste" (terme grec chargé d'histoire moderne) ni "burnt offering" (catégorie rituelle chrétienne). Premier emploi en *Genèse* 8:20 — acte inaugural après la re-création. Laissé en hébreu dans le corps du texte, expliqué dans les gloses. |
| מִזְבֵּחַ | *mizbeaḥ* | autel | De *zavaḥ* — égorger, sacrifier. Littéralement "le lieu d'égorgement". Traduit "autel" avec niveau 3 obligatoire à chaque première occurrence dans une Fondation : ==autel== (*mizbeaḥ* / מִזְבֵּחַ). |
| כֹּהֵן | *kohen* | **Kohén** | Intraduisible. Non pas "prêtre" (catégorie romaine/catholique anachronique qui réduit le terme à la fonction sacrificielle). Le **kohen** hébreu est l'intermédiaire fonctionnel qui maintient l'interface entre le domaine humain et le domaine divin — il tient les deux côtés ouverts l'un à l'autre. Pluriel : **kohanim**. Forme construite : *kohen* de/de l'alliance. Premier emploi en *Genèse* 14:18 — Malki-tsedeq, **kohen** de **ʾEl ʿElyon**. Central dans tout Vayiqra. Laissé en hébreu. |
| צֶדֶק | *tsedeq* | **tsèdèq** | Intraduisible. L'ordre juste cosmique, la conformité structurelle au bon fonctionnement de la réalité. Non pas "justice" au sens moral grec (*dikaiosunē*). Trois formes intraduisibles issues de cette racine : **tsedeq** (le concept), **tsaddiq** (l'adjectif : celui qui est dans l'ordre juste — premier emploi Genèse 6:9), **tsedaqah** (la forme nominale : l'état ou l'acte de juste-ordre — premier emploi Genèse 15:6). |
| רָשָׁע | *rashaʿ* | **řāshāʿ** | Intraduisible. L'opposé fonctionnel de **tsaddiq** : celui dont l'existence est structurellement déviée de l'ordre cosmique. Non pas "méchant" au sens moral subjectif — celui qui est de travers dans l'ordre fonctionnel. La paire **tsaddiq**/**rashaʿ** est constitutive du droit divin hébraïque et de tout le corpus des Neviʾim. Pluriel : **reshaʿim**. Premier emploi en *Genèse* 18:23. |
| אֲדֹנָי | *ʾAdonai* | **ʾĂdonāy** | Intraduisible. De *adon* (אָדוֹן) : le maître, le seigneur — *Adonai* = "mon seigneur/maître". Titre de maîtrise souveraine absolue adressé à **YHWH**. Distinct d'**ʾElohim** et de **YHWH**. Dans l'usage liturgique hébreu, *Adonai* deviendra la substitution prononcée pour **YHWH**. S'écrit seul ou combiné : **ʾAdonai** **YHWH**. Premier emploi en *Genèse* 15:2. |
| אֵל | *ʾEl* | **ʾÉl** | Intraduisible depuis le 31 août 2026. Le nom du dieu au sommet de l'ordre, au ==singulier== — la forme que tout le Levant partage, et derrière laquelle **ʾElohim** est le pluriel. Non « Dieu » : le mot français arrive chargé de dix-sept siècles de dogmatique, quand *El* ne dit qu'==une place== — celui qui assigne, celui dont dépend ce qui ne dépend de rien d'autre. C'est ce partage du mot avec les voisins qui rend possible la scène de *Bereshit* 14 : Malki-tsedeq bénit par **ʾEl ʿElyon**, et Avram répond en identifiant ce nom à **YHWH** — l'échange n'a de sens que si les deux hommes emploient ==le même mot==. Il vit surtout ==dans les Shemot== : Mikhaʾel (« qui est comme **ʾEl** ? »), Rafaʾel (« **ʾEl** guérit »), Yishmaʿel (« **ʾEl** entend »), Israel, Bet-El. Composés déclarés à part : **ʾEl ʿElyon**, **ʾEl Roʾi**, **ʾEl Shaddai**. Laissé en hébreu. |
| אֵל עֶלְיוֹן | *ʾEl ʿElyon* | **ʾÉl ʿÈlyōn** | Intraduisible. *Elyon* de *alah* (עָלָה) : monter, s'élever — El le Souverain élevé, l'El au sommet de l'ordre cosmique. Titre du dieu suprême dans les cosmologies proche-orientales voisines. En *Bereshit* 14, Malki-tsedeq l'emploie, Avram l'identifie à **YHWH** : **YHWH** **ʾEl ʿElyon**. Laissé en hébreu. |
| אֵל רֳאִי | *ʾEl Roʾi* | **ʾÉl Řŏʾī** | Intraduisible. De *El* (אֵל) + *roʾi* (רֳאִי) de *raʾah* (voir) : "El qui me voit", "El de la vision de moi". Nom divin unique dans toute la Bible — donné une seule fois, par Hagar, une servante égyptienne en fuite dans le désert. Première et unique occurrence en *Genèse* 16:13. Laissé en hébreu. |
| אֵל שַׁדַּי | *ʾEl Shaddai* | **ʾÉl Shadday** | Intraduisible. Étymologie débattue : *shadad* (שָׁדַד) : puissance absolue ; ou akkadien *šadu* : montagne ; ou *she-dai* (שֶׁ-דַּי) : "Celui-qui-suffit". Ce nom accompagne les moments où **YHWH** accomplit l'impossible humain. Premier emploi en *Genèse* 17:1. Laissé en hébreu. |
| מַלְאַךְ | *malʾakh* | **malʾākh** | Intraduisible. Non pas "ange" (catégorie grecque anachronique). L'envoyé-fonctionnaire de **YHWH** — de la racine *laʾakh* (envoyer, déléguer) : celui que **YHWH** mandate pour accomplir un acte dans le monde humain. Il n'est pas défini par sa nature mais par sa mission. Ambiguïté délibérée du texte : le **malʾakh** **YHWH** parle parfois en son propre nom, parfois comme **YHWH** lui-même. Pluriel : **malʾakhim**. Forme combinée : **malʾakh** **YHWH**. Premier emploi en *Genèse* 16:7. ==Malʾakhim nommés== : quand un envoyé céleste porte un nom (Mikhaʾel — premier de l'ONT, *Toledot Adam ve-Ḥawwah* ; Rafaʾel — *Sefar Gibbaraya*), c'est un ==nom propre== (sans gras, niveau 3 + glose à la première occurrence, §4.12), non un intraduisible — il garde la fonction de **malʾakh**. Tout nouvel être céleste nommé se décide avec l'auteur (règle des termes chargés). |
| קָנָה | *qanah* | fonder et maîtriser | Double dimension inséparable dans l'hébreu antique : créer/fonder ET acquérir/posséder. *Qoneh shamayim vaʾarets* = "fondateur et maître des Cieux et de la Terre" — formule du dieu suprême dans les textes proche-orientaux. |
| שָׁלִיחַ | *shaliaḥ* | **shālīaḥ** | Intraduisible. De *shalaḥ* (שָׁלַח) — envoyer, mandater. L'envoyé-mandaté : celui qui porte l'autorité de celui qui l'envoie et agit en son nom. Équivalent hébreu exact du grec *apostolos* — jamais "apôtre" dans l'ONT. Le *shaliaḥ* est défini par sa mission, pas par son statut. Pluriel : *shliḥim* (שְׁלִיחִים). Même logique fonctionnelle que *malʾakh* : défini par l'envoi, pas par la nature. |
| שִׁפְחָה | *shifḥah* | **shifḥāh** | Intraduisible. La servante attachée à la sphère d'une **ʾishshah** — non « servante » au sens d'un emploi qu'on occupe, mais une ==position dans une maison==. La **shifḥah** appartient à la sphère de sa maîtresse, et c'est ce qui la rend disponible pour un acte qu'aucun contrat de travail ne prévoit : être donnée en **ʾishshah** seconde afin d'engendrer au nom de la maîtresse — le droit familial proche-oriental le prévoit expressément (contrats de Nuzi). L'autre mot, *ʾamah*, désigne ==les mêmes femmes== (*Genèse* 30:3-4) ; *1 Samuel* 25:41 laisse seulement sentir la **shifḥah** plus bas. Corrigé le 23 décembre 2026 : ce document les séparait par la sphère, et le texte ne le fait pas. Traduire « servante » efface cette appartenance, et avec elle ce que le récit met en mouvement — ==Hagar== ne change pas d'emploi, elle change de sphère. Premier emploi *Genèse* 16:1. Laissée en hébreu. |
| דָּבָר | *davar* | **dāvāř** | Intraduisible. La parole ET la chose simultanément — en hébreu antique, la parole et la réalité qu'elle désigne sont le même mot. La distinction française parole/chose n'existe pas : **davar** est à la fois l'événement et la parole qui le nomme. Pluriel : **devarim**. *Devar YHWH* = le **davar** de **YHWH**. Premier emploi en *Genèse* 11:1 (*devarim aḥadim*). |
| מִילָה | *milah* | **mīlāh** | Intraduisible. De *mul* (מוּל) : circoncire. L'acte par lequel le signe de la **berit** est incisé dans la chair. Non pas "circoncision" — le terme latin réduit l'acte à sa dimension physique et perd la dimension covenantale de l'inscription. Premier emploi en *Bereshit* 17. |
| גּוֹי / גּוֹיִם | *goy* | **gōy** | Intraduisible. Le peuple-nation dans sa réalité territoriale, ethnique et politique constituée. Non pas "les nations" (abstraction) ni "les gentils" (catégorie religieuse tardive). Présent dès *Bereshit* 10 dans la table des nations ; terme actif de la promesse à Avraham en *Genèse* 17:4 (*av hamon goyim* : père d'une multitude de **goyim**). |
| עָרְלָה / עָרֵל | *ʿorlah* / *ʿarel* | **ʿořlāh** / **ʿāřél** | Intraduisible. De *aral* (עָרַל) : être couvert, non ouvert. La chair de l'**ʿorlah** est le lieu du signe de la **berit** ; mais le terme s'étend métaphoriquement : **ʿorlah** du cœur (*Deutéronome* 10:16), **ʿorlah** des lèvres (*Exode* 6:12), **ʿorlah** du fruit (*Lévitique* 19:23). **ʿarel** : celui qui a encore son **ʿorlah**, dont la chair n'a pas reçu le signe. Premier emploi en *Genèse* 17:11. |
| מִשְׁפָּט | *mishpat* | **mishpāt** | Intraduisible. De *shafat* (שָׁפַט) : juger, rendre une décision. L'acte de jugement rendu dans l'ordre cosmique — la décision qui discerne et ordonne correctement les parties. Non pas "justice" au sens abstrait grec (*dikaiosunē*) : le **mishpat** est concret, situationnel. Inséparable de **tsedaqah** dans tout le corpus : *tsedaqah umishpat* — l'ordre-juste et le jugement-juste sont le couple constitutif du droit divin hébraïque. Pluriel : **mishpatim**. Premier emploi en *Bereshit* 18. |
| נָחַם | *naḥam* | **nāḥam** | Intraduisible. ==Au-dedans de quelqu'un, quelque chose change de côté== : de la peine vers l'apaisement (« consoler », seul sens du piel), ou d'un dessein vers un autre (« revenir sur », au niphal). L'image des entrailles, que cette case portait, n'est soutenue par aucun dictionnaire : retirée le 23 décembre 2026. Même racine : le **shem** de Noaḥ (*Genèse* 5:29 — *yenaḥameinu* : "il nous **naḥam**era") et la consolation prophétique (*Ésaïe* 40:1 — *nachamu nachamu ami*). Appliqué à **YHWH** en *Genèse* 6:6 — le texte ne l'atténue pas. Premier emploi *Genèse* 5:29. |
| שֹׁפֵט | *shofet* | **shofét** | Intraduisible. De *shafat* (שָׁפַט) — même racine que **mishpat**. Celui qui exerce le **mishpat** dans une situation concrète : non pas le magistrat de tribunal (catégorie juridique moderne), mais celui qui rétablit l'ordre fonctionnel, qui discerne et ordonne. *Shofet kol haʾarets* ("le **shofet** de toute la Terre") — titre de souveraineté cosmique universelle de **YHWH** en *Genèse* 18:25. Le titre du livre *Shoftim* résonne directement : les **shoftim** de Yisraʾel sont ceux qui exercent le **mishpat** de **YHWH** dans l'histoire concrète. Pluriel : **shoftim**. Premier emploi en *Genèse* 18:25. |
| שְׁאוֹל | *Sheʾol* | **Shəʾōl** | Intraduisible. Le domaine bas où descendent les morts — non pas « l'enfer » (lieu de tourment, catégorie grecque/chrétienne tardive) ni « le séjour des morts » édulcoré. Le lieu du silence et de l'attente sous la Terre, où descend tout mort — **tsaddiq** comme **rashaʿ** — dans la cosmologie hébraïque (§6). Opposé structurel de la montée de l'âme grecque : on descend au **Sheʾol**, on ne s'envole pas. Premier emploi dans l'ONT en *Toledot Adam ve-Ḥawwah*. Laissé en hébreu. |
| תְּשׁוּבָה | *teshuvah* | **təshūvāh** | Intraduisible. De *shuv* (שׁוּב) : se retourner, revenir. Dans la Bible, c'est le verbe qui porte ce sens ; le nom le prend chez les rabbins. Le mouvement de retour vers **YHWH** **ʾElohim** — se réorienter vers la présence quittée. Non pas « repentance » (culpabilité subjective, §4.7) ni « pénitence » (mérite/satisfaction). Même logique fonctionnelle qu'**ʾemunah** — une posture relationnelle, non un sentiment. Premier emploi dans l'ONT en *Toledot Adam ve-Ḥawwah*. Laissé en hébreu. |
| הַשָּׂטָן | *ha-satan* | **ha-sātān** | Intraduisible. De *satan* (שָׂטָן) : accuser, s'opposer. **ha-satan** = *l'*accusateur, une ==fonction== du Conseil Divin (*Iyov* 1-2 ; *Zekharyah* 3) — non un nom propre dans ces deux textes : l'article défini « ha- » l'atteste. Sans article, en *1 Chroniques* 21:1, le mot devient un nom. Non le « Satan » dualiste (dieu rival, principe métaphysique du mal), ni le serpent d'Eden (qui reste le *naḥash* fonctionnel). Sa capacité à se transfigurer en lumière est corroborée par Shaul (2 Co 11:14). Traitement définitif réservé à *Iyov* ; introduit provisoirement en *Toledot Adam ve-Ḥawwah*. Laissé en hébreu. |
| טְבִילָה | *tevilah* | **təvīlāh** | Intraduisible. De *taval* (טָבַל) : plonger, immerger. L'immersion de retour — passer par les eaux pour se retourner vers **YHWH** **ʾElohim** : le mouvement de la **teshuvah** rendu par le corps. Non « baptême » (catégorie chrétienne tardive) ni « pénitence » (mérite). Le mikveh du Second Temple ; l'immersion de Yohanan « pour la teshuvah » (Mc 1:4). Premier emploi dans l'ONT en *Toledot Adam ve-Ḥawwah*. Laissé en hébreu. |
| מֶרְכָּבָה | *merkavah* | **mèřkāvāh** | Intraduisible. De *rakhav* (רָכַב) : monter (un char). Le mot ordinaire du char, que Ben Sira 49:8 donne à la vision de Yeḥezqeʾl — lequel ne l'écrit jamais. Le ==trône-char== de **YHWH** **ʾElohim**, contemplé en vision — Yehezqel (Ez 1), mode de la traversée architecturale (Nistarot) ; Shaul ravi au troisième ciel (2 Co 12). Non un « chariot » ordinaire. Premier emploi en corps de texte en *Toledot Adam ve-Ḥawwah*. Laissé en hébreu. |
| גַּן | *gan* | Jardin | De *ganan* (גָּנַן) — ==protéger, entourer==. Un espace ==clos et gardé==, non « la nature » : il a des bords, on peut en être chassé. Planté par **YHWH** **ʾElohim**, et confié à l'**ʾadam** pour qu'il le ==serve== et le ==garde== — deux verbes du service sacerdotal. Non *paradeisos*, le parc royal perse dont le grec a fait un séjour d'après la mort. |
| זֶרַע | *zeraʿ* | semence | Ce qui contient de quoi se continuer. Dit ==à la fois la graine et la descendance==, sans que l'hébreu sépare les deux — et c'est ce qui rend la promesse à Avraham lisible : le mot qui nomme le grain nomme la lignée. |
| תּוֹלְדוֹת | *toledot* | engendrements | De *yalad* (יָלַד) — enfanter. ==La formule qui structure tout *Bereshit*== : non une liste de noms mais ==ce qui est sorti de==. S'applique aussi aux Cieux et à la Terre (*Genèse* 2:4), ce qui interdit d'y voir une simple généalogie. |
| עֶרֶב | *ʿerev* | soir | ==Le coucher du soleil.== Les dictionnaires le rapprochent de l'akkadien *erēbu*, entrer : le soleil « entre ». « Se mêler » est une autre racine ; le soir où les formes se mêlent est l'image d'Ibn Ezra, et se donne comme telle. Le premier soir précède pourtant le soleil de trois jours : il naît de la séparation de la Lumière et des Ténèbres. |
| בֹּקֶר | *boqer* | matin | Le point du jour. On l'explique par une racine « fendre », connue par l'arabe et ==non attestée en hébreu==. Apparié à *ʿerev* dans la formule du §2.4 ; l'ONT lit dans les deux ==le rythme de la distinction==. |
| חֵן | *ḥen* | faveur | De *ḥanan* (חָנַן) — ==être favorable, faire bon accueil==. Il dit aussi le charme de quelqu'un (*Proverbes* 31:30). Dans « trouver *ḥen* aux yeux de », l'initiative appartient à celui qui donne. Il ne dit ==rien== du mérite de celui qui reçoit — ni qu'il en avait, ni qu'il n'en avait pas. « Faveur imméritée » importe donc une catégorie que l'hébreu n'emploie pas ici (§4.7). |
| תֵּבָה | *tevah* | arche | ==Non un navire== : le mot ne désigne aucune embarcation ailleurs, et il n'y a ni gouvernail, ni voile, ni proue. Une caisse qui flotte. Le corpus ne l'emploie qu'ici et pour le coffret de Moshe sur le Nil — ==deux fois, deux sauvetages par les eaux==. |

### 3.3 Créatures et catégories vivantes

| Terme hébreu | Translittération | Traduction ONT | Ce qu'il signifie |
|---|---|---|---|
| תַּנִּינִם | *tanninim* | dragons des eaux | Dans les cosmologies voisines : divinités chaotiques primordiales. Ici : Nefesh vivants parmi d'autres. |
| שֶׁרֶץ | *sherets* | qui grouillent | Catégorie fonctionnelle propre au milieu aquatique — le grouillement dense et foisonnant. |
| עוֹף | *ʿof* | créatures ailées | Étymologiquement "ce qui vole". |
| כָּנָף | *kanaf* | aile | Ce qui permet d'habiter le domaine aérien. |
| בְּהֵמָה | *behemah* | grands quadrupèdes | Les animaux de l'espace proche de l'homme — domestiques et domesticables. |
| רֶמֶשׂ | *remes* | rampants | De *ramas* — se mouvoir au ras du sol. |
| חַיָּה | *ḥayyah* | bêtes sauvages | La vitalité brute, la force animale non domestiquée. |
| נְפִלִים | *nefilim* | **Nəfīlīm** | Intraduisible. De *napal* (נָפַל) — tomber. Ceux qui sont tombés, ceux qui font tomber, ou les êtres de la chute : ==l'ambiguïté est délibérément maintenue==, le texte ne tranche pas. Jamais « géants » — la Septante a lu *gigantes* et l'imagerie a suivi, mais le mot ne dit rien de la taille. Ce sont des êtres ==sans identité fonctionnelle== : ni gardiens des Cieux ni serviteurs de la Terre, un poids déplacé entre les domaines que le franchissement de *Genèse* 6:1-4 a produit. Leur écho traverse le corpus — les **gibborim** du même verset, les **refaʾim** de *Bereshit* 14, ==Nimrod== « inauguration du **gibbor** » en *Genèse* 10:8, et tout le *Sefar Gibbaraya*. Premier emploi *Genèse* 6:4. Laissé en hébreu. |
| גִּבֹּר | *gibbor* | **gibbōř** | Intraduisible. De *gabar* (גָּבַר) — l'emporter, prévaloir. Celui dont la force brute fait le poids dans l'ordre des hommes. Non « héros » (l'excellence grecque) ni « vaillant » (vertu morale) : le **gibbor** ne pèse ni par la sagesse ni par la fidélité, seulement par sa capacité de contrainte. Pluriel **gibborim** ; le corpus écrit aussi *gibor*. Équivalent araméen **gibbarayaʾ**, titre du livre n° 37. *Genèse* 6:4 les nomme *anshei ha-shem* — « les hommes du **Shem** » : leur renom est un **Shem** de démesure, non d'ordre, et c'est ce que le *Sefar Gibbaraya* retourne en plaçant ==Gilgamesh== parmi eux. Premier emploi *Genèse* 6:4. Laissé en hébreu. |
| זָכָר | *zakhar* | mâle | Terme ==fonctionnel et biologique==, non social. Employé pour les animaux comme pour l'humain, et c'est le point : *Genèse* 1:27 ne décrit pas des rôles mais ==une capacité d'engendrer==. Distinct d'**ʾish**, qui dit la relation. |
| נְקֵבָה | *neqevah* | femelle | De *naqav* (נָקַב) — ==percer==. Terme fonctionnel apparié à *zakhar*, et employé de même pour les bêtes. Distinct d'**ʾishshah** comme *zakhar* l'est d'**ʾish** : ==le couple biologique n'est pas le couple relationnel==. |
| מְאֹרֹת | *meʾorot* | luminaires | De *or* (אוֹר), la Lumière du premier jour — ==mais ce ne sont pas la même chose==. Le verset 3 inaugure l'Ordre ; les *meorot* sont ==les instruments par lesquels il se mesure==. Délibérément non nommés « soleil » et « lune », qui sont des noms de divinités chez les voisins (§4.3). |

### 3.4 Les formes verbales hébraïques (*binyanim*)

L'hébreu biblique construit ses verbes sur sept formes (*binyanim*) qui modifient le sens d'une même racine. Ces formes apparaissent dans les gloses pour préciser comment un mot est construit et pourquoi son sens diffère de la racine simple. Référence pour le lecteur non-hébraïsant :

| Forme | Fonction | Exemple dans l'ONT |
|---|---|---|
| **Qal** | Forme simple active — l'action dans sa forme de base | *bara* (orchestrer) — Qal de ב-ר-א |
| **Niphal** | Forme passive ou réflexive — être fait / se laisser faire | *vayera* (se laissa voir) — Niphal de *raʾah* |
| **Piel** | Forme intensive active — action répétée, accomplie avec intensité | *dibber* (parla, adressé à) — Piel de *davar* |
| **Pual** | Forme intensive passive | — |
| **Hiphil** | Forme causative active — faire en sorte que / déclarer comme / traiter comme | *heʾemin* (emuna) — Hiphil de *aman* |
| **Hophal** | Forme causative passive | — |
| **Hitpael** | Forme réflexive-intensive — agir sur soi-même / marcher avec | *hithalekh* (marchait avec) — Hitpael de *halakh* |

Quand une glose écrit "hiphil de *aman*", elle dit : c'est la forme causative de la racine *aman* (être ferme) — soit "traiter comme ferme, s'appuyer sur". Quand elle écrit "niphal de *raʾah*", elle dit : c'est la forme passive-réflexive de *raʾah* (voir) — soit "se laisser voir, se révéler".

---

## 4. PRINCIPES DE TRADUCTION

### 4.1 Les gloses

Le lecteur occidental ne possède pas les réalités hébraïques en tête. Les gloses sont là pour expliciter ce que le lecteur hébreu comprenait implicitement par sa langue, sa culture et son vécu quotidien. Ce n'est pas de l'invention — c'est de la médiation culturelle nécessaire, dans la tradition des Targoums.

**Règle absolue :** On n'invente jamais — on explicite seulement dans les gloses.

**Le corps dit l'hébreu, la glose dit l'implicite.** Décision de l'auteur du
23 décembre 2026. Le verset se serre sur ce que l'hébreu écrit ; ce qu'un
Hébreu y entendait sans qu'on le lui dise passe dans la glose. ==Un mot que
l'hébreu n'a pas ne s'ajoute pas au corps==, même s'il est juste : *Genèse* 9:16
disait « porter attention *au mémorial vivant* de la **bəřīth** », et le verset
dit « porter attention *à* la **bəřīth** ».

**Une glose montre son appui, toujours.** Même jour, même décision, dans ses
mots : ce n'est pas *« interprétation venue de nulle part que l'ONT a envie
d'inventer »*, et l'écrire ainsi *« décrédibilise les gloses, qui sont là pour
expliciter, pas pour donner une opinion arbitraire, mais une explicitation un
peu midrashique et prophétique »*. Donc :

- ==« l'ONT y lit », « l'ONT entend », « la lecture de l'ONT » ne s'écrivent
  plus== comme seule raison. On dit ce que le texte porte, et par quoi on le
  sait ;
- les appuis, dans cet ordre : la forme du mot (racine, binyan, genre, nombre,
  article, ordre des mots) ; un autre verset où le même mot fait la même chose ;
  la structure du récit ; une tradition ==lue et nommée== — Rashi, le Midrash, le
  Targoum, le Zohar, la Septante ;
- quand l'hébreu laisse deux lectures, on donne les deux et ce qui appuie
  chacune ;
- ==sans appui, la glose se retire==. Et une lecture ne se déguise pas en
  constat : on ne supprime pas « l'ONT y lit » pour laisser une affirmation
  nue.

**Une glose dit de quelle racine vient la forme.** Décision de l'auteur du
8 septembre 2026. Quand le niveau 3 porte une ==forme fléchie== et non le lemme,
la glose l'y ramène :

    ==formula== (*wayomer* / וַיֹּאמֶר) *[*wayomer* — de *amar* : la parole
    performative, qui accomplit ce qu'elle énonce]*

Le corpus le faisait déjà ==trente-huit fois==, sans que ce soit écrit —
*zeʿaqah* de *zaʿaq*, *wayitsḥaq* de *tsaḥaq*, *dibber* de *davar*. La règle
ne fait qu'en tirer la pratique.

**Elle double la déclaration de la fiche, et c'est voulu.** Elles ne servent pas
le même lecteur : la fiche sert ==celui qui touche== — et le pipeline qui
résout ; la glose sert ==celui qui lit== et veut savoir sur place, sans quitter
la page.

**Le sens du transport — décision de l'auteur du 30 août 2026.** *La restitution
ramène le monde antique vers le lecteur, jamais l'inverse.* Que le lecteur se
trouve porté à l'intérieur de l'époque est ==l'effet recherché==, et il est
glorieux quand il advient ; mais ce n'est pas le point de départ, et on ne peut
pas l'exiger de lui pour qu'il comprenne la page.

**Ce que cette règle décide en pratique : la densité de glose.** Elle se mesure
sur le lecteur qui arrive ==sans rien==, non sur celui qui sait déjà — et c'est
tout le piège, car ==celui qui écrit a fini par savoir==. À force de fréquenter
ce monde, l'implicite cesse de se voir : on le lit sans le remarquer, donc on ne
le glose pas, et l'on croit avoir été sobre quand on a été muet.

**D'où la contre-mesure, et elle est arithmétique.** La référence est *Bereshit*
4, verrouillé : ==2,69 gloses par verset== dans le corps. Une **parashah** qui
tombe très en dessous n'est pas plus sobre — elle a laissé l'implicite implicite.
Compter avant de clore coûte une commande, et c'est le seul contrôle qui ne
dépende pas de ce que le traducteur a fini par trouver évident.

**Et pour un livre dont le témoin est second, ce n'est pas la bonne mesure.**
Relevé du 9 septembre 2026, par la session du pipeline. La densité par verset
suppose de l'hébreu à commenter ; là où il n'y en a pas, elle punit le
traducteur pour un manque qui n'est pas le sien.

Le rapport qui sépare vraiment est ==gloses / niveaux 3== :

    livre                    vers.   gl/vers   n3/vers   gl/n3
    bereshit                   495      2,09      3,14    0,67
    chazon-avraham             157      1,04      0,25    4,21
    sefar-gibbaraya            180      0,36      0,46    0,78
    toledot-adam-ve-ḥawwah     106      0,40      0,58    0,69

Lisez la dernière colonne. Le *Ḥazon Avraham* a ==le plancher de niveau 3 le
plus bas du corpus== — 0,25, structurel, il ne nous parvient dans aucune langue
qui soit la sienne — et il glose ==quatre fois== son niveau 3. Il a ==découplé
les deux==, ce que ce paragraphe demande.

Le *Sefar Gibbaraya* et *Toledot* glosent à 0,78 et 0,69 — ==le rapport de
*Bereshit*==. Ils se comportent comme un livre normal, c'est-à-dire qu'ils
glosent ==à proportion de l'hébreu disponible==, et l'hébreu disponible y est
presque nul.

==Ce n'est donc pas un manque d'effort, c'est un couplage.== Le réflexe est
juste — une glose autour d'un niveau 3 — et il ne peut rien produire dans un
texte qui n'a pas de niveau 3 à porter.

**La cible se dérive d'un pair, non de *Bereshit*.** 2,69 est la mesure d'un
récit dense en hébreu jouable, et rien ne dit qu'elle vaille pour un texte de
vision araméen. ==Le chiffre à viser est le `gl/n3` du *Ḥazon Avraham*, 4,21==,
parce qu'il vient d'un texte ==du même régime== et qu'il est ==déjà atteint dans
ce corpus==. Ce n'est pas une exigence théorique : c'est un seuil que le vault a
tenu une fois.

**L'arithmétique interne est une explicitation, non un apport.** Décision du
9 septembre 2026, prise sur les généalogies de *Bereshit* 5.

Additionner des nombres que le corpus donne ==n'importe rien du dehors== : cela
révèle ce que le texte contient déjà. Et une généalogie ne donne ==que== des
nombres — c'est sa forme entière. Un lecteur ancien qui recevait une liste
d'âges recevait quelque chose ==fait pour être compté==.

Trois exemples, tous vérifiés à l'unité :

    Metoushelaḥ   187 + 182 + 600 = 969   il meurt ==l'année même des eaux==
    Lamekh         777 − 182 = 595         il meurt ==cinq ans avant==
    le mabbul      du 17/2 au 17/7 = 150 j des mois de ==trente jours==

**La condition est dans la formulation.** La glose dit ==ce que les nombres
donnent==, jamais ce que le texte dirait : *« la somme est là pour qui
compte »*, non *« le corpus enseigne que »*. ==Le corpus ne fait jamais la somme
lui-même==, et la glose ne doit pas le lui faire dire.

Ce qui reste interdit est inchangé : tirer un ==sens== du calcul. Que
Metoushelaḥ meure l'année des eaux se constate ; ce que cela ==signifierait==
relève du commentaire, et le §4.9 demande de laisser le texte muet là où il
l'est.

*Le niveau 3 obéit à une autre logique et peut légitimement être plus rare* —
dans un livre qui ne nous parvient dans aucune langue qui soit la sienne, on
s'abstient là où la chaîne ne donne rien (§4.14). ==La glose n'a pas cette
excuse== : expliciter ne demande pas d'hébreu.

### 4.2 La traduction vs le commentaire

Le corps du texte contient uniquement ce que l'hébreu dit directement. Les gloses contiennent l'explicitation du champ sémantique. Les deux sont distincts visuellement et fonctionnellement.

### 4.3 La démythologisation

Le texte hébreu démythologise systématiquement les cosmologies voisines (babylonienne, ougaritique, cananéenne, égyptienne). Chaque fois qu'un mot ou une réalité renvoie à une divinité ou un mythe des nations environnantes, le texte hébreu le réduit à un instrument fonctionnel dans le système cosmique d'Elohim. Cette démythologisation doit toujours être signalée dans les gloses.

**Exemples déjà traités :**
- Les grands dragons des eaux (*tanninim*) — verset 21
- Les luminaires non nommés (soleil/lune) — verset 16
- Les étoiles mentionnées en parenthèse — verset 16

### 4.4 Les mots intraduisibles

Certains mots hébreux sont trop riches pour être traduits en français sans perte majeure. Ils sont laissés en hébreu dans le corps du texte, en **gras**, et expliqués dans les gloses. Liste complète des formes à baliser → section 2.5. Définitions complètes → section 3.

### 4.5 Le mérisme

Figure hébraïque qui exprime la totalité en nommant les deux extrémités d'un spectre. Toujours signaler dans les gloses.
- "Les Cieux et la Terre" = la totalité du cosmos
- "Les jours et les années" = la totalité du temps

### 4.6 La parole performative

La parole divine (*wayomer* / וַיֹּאמֶר) n'est jamais descriptive — elle est performative. Elle accomplit ce qu'elle énonce. Toujours formulé avec "Elohim formula" — jamais "Elohim dit".

### 4.7 Règle fondamentale — Aucune influence extérieure

**Règle absolue pour tout l'ONT :** Les gloses ne doivent jamais importer de catégories théologiques, philosophiques ou culturelles extérieures à l'ontologie hébraïque antique fonctionnelle. Sont strictement interdits dans les gloses :
- Les catégories théologiques protestantes (grâce non-méritée, mérite, prédestination, substitution pénale, etc.)
- Les catégories théologiques catholiques (mérite, satisfaction, infusion de grâce, etc.)
- Les catégories philosophiques grecques (âme/corps, essence/accident, universel/particulier, etc.)
- Les catégories morales modernes (culpabilité subjective, innocence, justice punitive, etc.)

Chaque glose doit se fonder **exclusivement** sur : la sémantique hébraïque du mot, le contexte du Proche-Orient ancien, la logique fonctionnelle du cosmos hébreu. Si une explication exige une catégorie extérieure, c'est un signal que l'explication est fausse.

**Exemple de faute :** *ḥen* rendu comme "faveur non méritée" — importe la catégorie protestante de la grâce. *Ḥen* dit uniquement que l'initiative appartient au donneur, non au receveur. Le mérite n'est pas une catégorie hébraïque antique.

### 4.8 Les échos structurels (chiasme et reprises lexicales)

Quand un passage reprend délibérément le vocabulaire d'un passage antérieur pour créer un écho structurel, le signaler dans les gloses pour le lecteur français qui ne perçoit pas l'hébreu. Formule type : *[écho délibéré de Gn 1:2 — même formulation hébraïque]*.

**Exemple appliqué :** En *Bereshit* 7 (*Genèse* 8:1), **ʾElohim** fait passer une *ruaḥ* sur l'**ʾeretz** : les deux mots de *Genèse* 1:2, *ruaḥ* et **ʾElohim**, reviennent ensemble — c'est la signature littéraire de la re-création. Ce n'est pas une reprise mot pour mot, et la glose ne doit pas le dire : *Genèse* 1:2 porte le construit (*ruaḥ ʾElohim*), *Genèse* 8:1 une **ruaḥ** sans possessif, sur l'**ʾeretz** et non sur les eaux. Le vault l'a écrit trois fois (ici, et dans les fiches de [[Noaḥ]] et du **mabbul**), corrigé le 16 décembre 2026 sur le témoin. Ce chiasme décréation/re-création (les eaux montent → tout périt ; les eaux descendent → la Terre réapparaît) doit être rendu visible dans les gloses à chaque reprise lexicale significative.

### 4.9 Le silence narratif délibéré

Quand le texte hébreu lui-même ne commente pas une scène, les gloses doivent respecter ce silence. Ne pas surcharger de gloses ce que le texte a voulu sobre.

**Exemple appliqué :** Le corbeau et la colombe (*Genèse* 8:6-12) — deux envois d'oiseaux, aucun commentaire du narrateur. Le silence est le message. Les gloses restent minimales : on identifie les animaux (*orev* / עֹרֵב ; *yonah* / יוֹנָה) et on laisse le texte parler seul.

### 4.10 Les chiffres fonctionnels hébraïques

Certains nombres hébreux sont des **unités fonctionnelles**, non des durées physiques exactes. Signaler dans les gloses leur valeur fonctionnelle à leur première occurrence dans chaque contexte.

- **40** (*ʾarbaʿim* / אַרְבָּעִים) — unité de transformation : la durée qu'il faut pour qu'une réalité se transforme fondamentalement. 40 jours de pluie (Gn 7), 40 ans au désert, 40 jours de Mosheh sur la montagne. Signaler : *[quarante — unité fonctionnelle hébraïque de la période de transformation]*.
- **7** (*shevaʿ* / שֶׁבַע) — unité de plénitude et d'accomplissement.

### 4.11 Restituer les ambiguïtés — ne pas résoudre ce que le texte ne résout pas

**Règle absolue :** Quand une construction hébraïque est structurellement ambiguë, l'ambiguïté est une information — elle doit être restituée, pas effacée. L'ONT restitue, il ne commente pas et ne tranche pas.

**Dans le corps du texte :** choisir une formulation française qui ne ferme pas l'ambiguïté quand c'est possible, ou qui la laisse suffisamment ouverte.

**Dans les gloses :** présenter explicitement toutes les lectures disponibles dans l'hébreu sans en choisir une. Formuler : "Le texte ne tranche pas", "L'hébreu laisse les deux lectures disponibles", "L'ambiguïté est dans la structure même de la phrase."

**Exemple appliqué :** *achi Yafet haggadol* (*Genèse* 10:21) — haggadol peut qualifier Yafet ("le frère de Yafet-l'aîné") ou qualifier achi ("le frère aîné de Yafet"). Le texte ne résout pas l'ordre de naissance — la glose présente les deux lectures sans trancher.

#### Quand le français n'a aucune forme neutre — 12 septembre 2026

**Tout ce qui précède suppose qu'une formulation ouverte existe.** Le §4.11 dit
de *« choisir une formulation française qui ne ferme pas l'ambiguïté quand c'est
possible »* — et il y a une famille de cas où ==ce n'est jamais possible==, parce
que l'écriture française oblige à trancher avant même qu'on ait choisi ses mots.

Ce n'est plus alors une ambiguïté ==de l'hébreu== qu'il faut restituer : c'est
une distinction ==que le français impose== et que l'hébreu ne fait pas. Les deux
se ressemblent et ne se traitent pas pareil.

**Le cas fondateur est la majuscule**, et il a été trouvé en s'y trompant.

L'hébreu n'a pas de majuscule. Ce n'est pas une lacune de graphie : c'est qu'il
ne distingue pas, à la lettre, le nom d'une personne du nom d'une espèce. Le
français, lui, ==n'a aucun état muet== — tout nom écrit est capitalisé ou ne
l'est pas, et les deux affirment quelque chose :

    ʾAdam    le français affirme : c'est une personne
    ʾadam    le français affirme : c'est une espèce, pas une personne
    אָדָם     l'hébreu n'affirme ni l'un ni l'autre

**Le piège est que l'une des deux fermetures se voit et l'autre non.** La
majuscule saute aux yeux, donc on la reconnaît comme un choix ; la minuscule
==passe pour l'absence de choix==, alors qu'elle en est un aussi. Un raisonnement
qui oppose *« celle-ci résout »* à *« celle-là laisse ouvert »* est donc
suspect par construction — ==il faut vérifier que la seconde est réellement
neutre==, et le plus souvent elle ne l'est pas : elle est seulement la fermeture
la moins visible.

C'est exactement ce qui s'est produit le 12 septembre 2026. J'ai proposé la
minuscule ==au motif qu'elle n'affirmait rien==, converti soixante-huit
occurrences d'un livre verrouillé sur cet argument, et l'auteur a relevé la
faute : *« le simple fait de mettre en minuscule c'est un choix énorme — ça
résout un flottement que l'hébreu porte par son absence de majuscule »*. La
passe a été défaite.

**La règle : le corps prend la forme forcée, et la glose dit qu'elle l'est.**

Il faut bien écrire quelque chose, donc on choisit — sur le critère de ==la
fermeture qui coûte le moins==, mesurée et non déduite. Mais ce choix ne peut
pas rester muet : le lecteur qui voit une minuscule la lira comme une donnée du
texte, et il aura tort. La glose lui dit que ==le français a été forcé==, selon
les formules que le §4.11 donne déjà : *« l'hébreu ne distingue pas »*, *« la
forme française est contrainte, le texte ne tranche pas »*.

C'est la même opération qu'au §4.11, déplacée d'un cran : là on restitue une
ambiguïté que le texte porte, ici on restitue ==une distinction que notre
écriture ajoute==.

**Les autres cas, relevés et non traités.** Le français force au moins trois
autres choix que l'hébreu ne fait pas, et aucun n'a été examiné :

| ce que le français impose | ce que l'hébreu fait |
|---|---|
| une majuscule ou pas | rien — une seule forme de lettre |
| un genre grammatical | il en a un, ==mais pas le même== — la **Ruaḥ** est féminine |
| un temps verbal | il marque ==l'aspect==, accompli ou non, pas la position dans le temps |

Le troisième est le plus lourd et le plus ancien : chaque verbe traduit tranche
déjà entre passé, présent et futur, là où l'hébreu dit seulement si l'action est
==menée à son terme== ou non. Le corpus le fait à chaque ligne depuis le début.
==Ce n'est pas un chantier à ouvrir aujourd'hui== — c'est une dette à connaître,
et cette table existe pour qu'on ne la redécouvre pas une troisième fois.

### 4.12 Les noms propres

**Règle absolue pour tout l'ONT :** Les prénoms et noms propres hébreux sont conservés dans leur forme hébraïque originale — jamais dans leur forme latine ou française traditionnelle.

- Qayin (jamais Caïn), Hevel (jamais Abel), Ḥawwah (jamais Ève), Noaḥ (jamais Noé), Avraham (jamais Abraham), etc.
- **Cette règle s'applique aussi aux noms géographiques :** Sedom (jamais Sodome), Amorah (jamais Gomorrhe), Yarden (jamais Jourdain), Ḥevron (jamais Hébron), Mitsrayim (jamais Égypte dans les renvois géographiques), Kenaʿan (jamais Canaan), etc. **Ethnonymes de même** : *Mitsri* (masc.) / *Mitsrit* (fém.) / *Mitsrim* (pl.) — jamais « Égyptien(ne) » (ex. « Hagar la Mitsrit », *Bereshit* 16 ; « les Mitsrim », *Bereshit* 12). Pour l'emploi **adjectival** (langue, culture, architecture d'un peuple), utiliser « de Mitsrayim » (ex. « fortifications de Mitsrayim », « titre royal de Mitsrayim »).
- **La règle vaut dans le corps du texte ET dans les gloses** — ne jamais écrire la forme française même dans une glose d'explication.
- Raison : les noms hébreux sont sémantiquement chargés — leur étymologie est partie intégrante du texte. Traduire le nom en efface le sens.
- **Règle absolue — niveau 2 ET niveau 3 obligatoires :** À la première occurrence de chaque nom propre dans chaque **parashah**, le nom doit porter à la fois son niveau 3 (translittération / הָעִבְרִית) ET sa glose (expliquant l'étymologie et la signification fonctionnelle du Shem). Exemple : Yafet (*Yafet* / יֶפֶת) *[de pata : étendre, élargir — son Shem porte la dotation que Noaḥ lui formulera]*. Les occurrences suivantes du même nom dans la même unité n'ont pas besoin de répéter la glose — le nom seul suffit.
- **Règle des cinq premières occurrences — lieux ET personnages :** Pour tout nom propre (lieu, ville, région, mais aussi personnage) apparaissant pour la première fois dans l'ONT, maintenir une brève glose d'identification dans les cinq premières occurrences à travers tout l'ONT (pas seulement dans l'unité). Pour un lieu : identifier le contexte géographique. Pour un personnage : rappeler brièvement qui il est et son rôle fonctionnel. Passé les cinq occurrences, le nom seul suffit — le lecteur connaît. Exemple appliqué pour les lieux : Bereshit 10. Exemple appliqué pour les personnages : Nimrod identifié à chaque réapparition dans ses cinq premières occurrences comme *[Nimrod — le *gibor* de Bereshit 10, fondateur de Bavel et Nineve]*.

### 4.13 Les orientations cardinales — registre littéraire classique

**Règle absolue pour tout l'ONT :** Les directions cardinales sont toujours exprimées dans leur forme littéraire classique française — jamais dans les termes modernes courants.

| Terme moderne | Forme ONT |
|---|---|
| nord | septentrion |
| sud | midi |
| est | orient |
| ouest | occident |
| nord-ouest | nord-occident |
| nord-est | nord-orient |
| sud-ouest | midi-occident |
| sud-est | midi-orient |
| septentrional(e) | septentrional(e) |
| méridional(e) | méridional(e) |

**Cette règle s'applique** : au corps du texte (niveau 1), aux gloses (niveau 2), et aux notes de bas de section. Elle vaut pour les expressions prépositionnelles ("au septentrion de", "à l'orient de", "à l'occident de") comme pour les emplois nominaux ("le septentrion", "le midi", "vers l'orient").

**Raison :** Nord/sud/est/ouest sont des termes modernes qui jettent une note anachronique dans le registre de l'ONT. Septentrion/midi/orient/occident sont les formes littéraires classiques, cohérentes avec la gravité et l'ancienneté du texte.

### 4.14 La datation à plusieurs niveaux

Dater un texte par son seul manuscrit est l'erreur de l'historien moderne. L'ONT est une histoire **ontologico-fonctionnelle** : elle distingue **trois dates**.
- **Date d'émergence** — quand la *réalité* est entrée dans le monde. Datable depuis l'intérieur du réel (p. ex. « dès le Jardin d'Eden »), non une métaphore.
- **Date de transmission** — quand la vérité circulait, vivante et courante à une époque, avant sa fixation.
- **Date de consignation** — quand le témoin que nous tenons a été mis par écrit.

Les trois découlent du modèle **déclin → recouvrement** : la réalité est ancienne, l'écrit est tardif — un fragment recouvré. Le moderne colle tout sur la consignation et croit avoir daté le texte.

**On ne glose pas la syntaxe d'un passage que l'ONT a reconstruit.** Règle
écrite le 9 septembre 2026, sur un cas du *Sefar Gibbaraya*.

Plusieurs livres du corpus étendu ne nous parviennent qu'en fragments, et leurs
feuilles d'introduction disent lesquels de leurs versets ==suivent de près les
composantes attestées== et lesquels sont ==une expansion contrôlée==. Cette
distinction n'est pas un scrupule d'apparat : ==elle commande ce qu'une glose
peut dire==.

Sur un passage attesté, l'ordre des mots, le choix d'un passif, la place d'un
nom sont ==des faits du témoin== et se glosent comme tels. Sur une expansion,
ce sont ==des faits du restituteur== — et les commenter revient à ==prêter au
texte ancien une intention qui est celle de sa reconstruction==.

    ✗  « trois verbes de suite et pas un sujet — la lettre ne dit jamais qui »
    ✗  « l'ordre des mots est instructif : ici la place arrive avant le nom »

Ce qui reste permis, et qui est l'essentiel : ==gloser ce que le passage porte==
— la realia, le genre, les échos vers le corpus attesté, la logique du monde
qu'il met en scène. Ce sont des choses que la reconstruction ==transmet== ; sa
syntaxe est ce qu'elle ==ajoute==.

==Le contrôle est simple== : avant de gloser une forme, regarder si la feuille
d'introduction range ce verset parmi les composantes attestées ou parmi
l'expansion. Le §4.14 dit déjà de s'abstenir de niveau 3 là où la chaîne ne
donne rien ; ==la même prudence vaut pour la glose de forme==.

### 4.15 Le régime d'auteur

La notion antique d'auteur est **fonctionnelle**, non moderne-individuelle. Deux régimes :
- **Auteur attesté et de sa main** — identifiable, il a réellement produit le texte (ex. les *Igerot* de Shaul).
- **Auteur qui restitue** — le nom marque la *provenance et l'autorité* d'une vérité, non le scribe physique. Ce n'est pas une fraude : écrire sous un nom révéré déclare que la vérité appartient à ce courant.

Ainsi la Torah est mosaïque par **autorité**, non par chaque trait de plume : *Devarim* 34 raconte la mort de Mosheh, et *Bava Batra* 14b-15a le reconnaît depuis toujours (Yehoshua écrivit les derniers versets). Le régime d'auteur nomme *à qui la vérité appartient*, pas seulement *quelle main a tenu le calame*.

### 4.16 L'infinitif absolu — l'hébreu double le verbe, le français aussi

**Décision de l'auteur du 8 septembre 2026.** L'hébreu pose parfois le verbe
==deux fois== : d'abord à l'infinitif nu, puis conjugué — *mot tamut*
(מוֹת תָּמוּת), *harbeh arbeh* (הַרְבָּה אַרְבֶּה). Ce n'est pas une redondance de
style : la forme nue ==renforce== la forme conjuguée, et le français n'a pas
cette machine.

**La forme retenue : infinitif, virgule, verbe conjugué.**

    mot tamut        mourir, tu mourras
    akhol tokhel     manger, tu mangeras
    harbeh arbeh     multiplier, je multiplierai
    yadoaʿ tedaʿ     savoir, tu sauras
    hayo yihyeh      devenir, il deviendra

**Pourquoi l'infinitif et non le participe.** « Mourant, tu mourras » se lit
==pendant que tu meurs, tu mourras== : le participe français pose une
==simultanéité==. L'hébreu ne pose aucun temps — *mot* est une forme ==nue==,
sans personne et sans moment, qui nomme l'action sans la situer.

L'infinitif français fait ==la même opération==, et placé en tête il est une
vraie tournure d'insistance : *« Mourir, tu mourras »* se lit *« pour ce qui
est de mourir : tu mourras »*. Ce n'est pas un calque, c'est ==une
topicalisation== — exactement ce que l'hébreu fait en avançant l'infinitif.

**La valeur se dit dans la glose, jamais dans le corps.** La construction porte
==deux valeurs== selon le contexte, et le corps ne les distingue pas :

- ==la certitude== — *mot tamut* ne dit pas « tu risques de mourir » mais que
  ==cela aura lieu==. C'est le cas des verbes d'état ;
- ==l'intensité== — *harbeh arbeh* ne dit pas « il est sûr que je multiplierai »
  mais ==en très grande mesure==. C'est le cas des verbes de quantité.

Le corps double toujours de la même façon ; ==c'est la glose qui nomme la
valeur==. Le lecteur voit ainsi la même opération partout et apprend à la lire,
au lieu de rencontrer deux tournures françaises sans savoir qu'elles rendent
un seul geste hébreu.

**L'état où la règle a été trouvée.** ==Sept occurrences, six traitements== —
et deux versets consécutifs du même chapitre en portaient deux différents :

    akhol tokhel   Genèse 2:16   « tu peux manger en mangeant »      gérondif
    mot tamut      Genèse 2:17   « mourant, tu mourras »             participe
    lo mot temutun Genèse 3:4    « Mourants, vous ne mourrez pas »   participe pluriel
    harbeh arbeh   Genèse 3:16   « J'augmenterai grandement »        ==effacé==
    yadoaʿ tedaʿ   Genèse 15:13  « Sache, sache »                    impératif doublé
    harbeh arbeh   Genèse 16:10  « Je multiplierai, multipliant »    verbe + participe
    hayo yihyeh    Genèse 18:18  « deviendra vraiment »              ==effacé==

==Les gloses nommaient déjà la construction== là où le corps l'écrasait : celle
de 2:13 décrit le doublement de 2:12 ==et en donne le bon rendu==, que le corps
de 2:12 n'employait pas. L'apparat savait ; le corps ne suivait pas.

**Ce que l'effacement coûte, mesuré sur un cas.** En *Genèse* 3:4, le serpent
ne discute pas la parole du Jardin : ==il en reprend la forme==. *Mot tamut*
devient *lo mot temutun* — la construction qui portait l'irréversibilité de la
mort, retournée pour porter celle de la survie. ==Une contre-parole de puissance
formelle égale.== Rendre l'une par un doublement et l'autre par un adverbe
==efface l'affrontement== et laisse une simple contradiction de contenu.

**Deux coquilles sorties de la même passe.** Le corpus écrivait *akol tokhel* —
or אָכֹל porte un ==kaf sans dagesh==, donc `kh` (§2.9) : *akhol*. Et la même
formule s'écrivait *harbeh* en *Bereshit* 3 et *harba* en *Bereshit* 16. Le
premier mot de *yadoaʿ tedaʿ* perdait en outre son ==ayin final==.

### 4.17 Le regard qui évalue et le regard qui convoite

**Décision de l'auteur du 10 septembre 2026.** L'hébreu écrit cinq fois dans
*Bereshit* la même construction : `וַיַּרְא` + `אֶת` + objet plein + `כִּי` +
ce qui est constaté. Elle se rend ==en deux verbes==.

    examina [la chose] — et constata qu'elle était [ainsi]

**Pourquoi deux verbes.** La particule `אֶת` marque un ==objet direct plein==,
et sa présence installe ==deux temps== : le regard porte d'abord sur une chose,
le constat vient après, dans une seconde proposition. C'est ce que les
grammairiens nomment un ==objet proleptique== — du grec *prolēpsis*, la prise
par avance : l'objet est saisi en avance sur ce qui le décrira.

Le rendre d'un seul verbe — « vit que la chose était ainsi » — fond les deux
temps, ce que le français fait naturellement et que l'hébreu n'a pas fait. Les
deux rendus sont grammaticalement défendables ; ==le doublement est celui qui
respecte la construction==, et c'est lui qui est retenu.

**La variante en *wehinneh* prend un tiret**, et lui seul : `וַיַּרְא` + `אֶת` +
`וְהִנֵּה` donne « examina la Terre — et voilà qu'elle s'était corrompue »
(*Genèse* 6:12). ==Le tiret appartient à cette forme==, non à la forme en
*ki*, qui enchaîne sans lui (*Genèse* 1:4).

#### Et pourtant la règle ne vaut pas partout — c'est délibéré

**Décision de l'auteur, dans la même journée et dans le même souffle que la
précédente.** *Le vivant peut être singulier.*

Deux versets rendent cette construction ==d'un seul verbe==, et ils ont raison
de le faire :

| réf | qui regarde | ce qui suit immédiatement |
|---|---|---|
| *Genèse* 6:2 | les fils d'**ʾElohim** regardent les filles | « et ils ==prirent== des **ʾishah** » |
| *Genèse* 12:14 | les Mitsrim regardent l'**ʾIshah** | Sarai est ==emmenée== chez Pharaon |

La glose verrouillée de 6:2 en donne le motif, et il est ==narratif, non
syntaxique== :

> ce n'est pas le regard évaluateur du maître d'œuvre — c'est le regard de désir
> qui précède la prise

Celle de 12:14 va plus loin encore : elle ==insiste== sur le verbe unique —
*« tout le passage tient sur un seul verbe »*. L'ONT n'y a pas seulement écrit
un verbe : il a écrit une glose pour dire que le verbe unique ==est le point==.

**Le partage se lit donc ainsi**, et il n'est pas une exception à la règle mais
==une seconde règle, de rang narratif== :

- ==le regard qui évalue== — inspecter un ouvrage pour vérifier qu'il remplit sa
  fonction : deux verbes. C'est **ʾElohim** en 1:4 et 6:12 ;
- ==le regard qui convoite== — repérer ce qu'on veut avant de le prendre : un
  seul verbe. Il est toujours suivi d'une prise.

#### Ce que ce cas enseigne, et qui déborde très largement le verbe *raʾah*

**On ne fait pas des mathématiques linguistiques.** L'hébreu est ==une langue
vivante==, et ce qui est vivant peut être singulier : une règle du corpus n'a
pas à s'appliquer partout de la même façon pour être une règle.

C'est le cœur de ce qu'est l'ONT — ==une restitution==, qui transporte le
lecteur dans le passé pour que le sens lui parvienne au présent. Une restitution
sert le sens ; ==un système se sert lui-même==. Quand les deux divergent, c'est
le sens qui commande.

**D'où la marche à suivre, quand une construction identique paraît deux fois.**
Ne pas conclure de la syntaxe seule. Demander ==ce que la scène fait== :

1. **regarder ce qui suit le verset.** Un regard suivi d'une prise n'est pas un
   regard suivi d'une séparation ;
2. **regarder qui regarde.** Le sujet divin et le sujet humain n'accomplissent
   pas le même acte sous le même mot ;
3. **regarder ce que les gloses du corpus disent déjà.** Elles portent souvent
   l'arbitrage, écrit par l'auteur, avant que la règle ait été formulée.

**Le contrôle qui aurait évité l'erreur du 9 septembre**, où *Genèse* 13:10 a
été aligné sur 1:4 au motif que la syntaxe était identique : ==une règle
syntaxique ne se vérifie pas sur la syntaxe==. Elle se vérifie sur toutes ses
occurrences, en regardant ce que chacune raconte. Sur cinq occurrences, quatre
étaient déjà tranchées et deux d'entre elles disaient l'inverse de la règle
qu'on croyait appliquer.

### 4.18 La méthode ONT — écrire comme un Hébreu l'aurait écrit

**Décision de l'auteur du 31 décembre 2026**, prise en relisant *Tōlədōth* face à
son texte grec : *« ce que je veux, c'est que tout soit écrit comme un Hébreu
l'aurait écrit »*, puis : *« garder cette méthode de restitution pour tous les
livres, qu'ils soient écrits en hébreu ou pas »*.

Être exact ne suffit pas. Une phrase peut rapporter fidèlement le grec et rester
==pensée en français== : un nom abstrait, un sentiment sans corps, une cause qui
flotte. L'ontologie hébraïque antique n'est pas un contrôle qu'on passe à la fin :
==c'est depuis elle qu'on écrit==.

**Les quatre pas, pour chaque verset :**

1. ==Le témoin d'abord==, et ==sur le manuscrit== (§9, étape 2), mot à mot, dans sa langue : hébreu, araméen, grec, latin,
   slavon, guèze, syriaque. Quand un livre en a plusieurs, son introduction dit
   lequel commande.
2. ==La tournure hébraïque== : comment la Bible hébraïque dit-elle cette chose ? On
   la cherche dans `sources/he-wlc/` et par le pont Septante, et l'on note le
   verset. Une tournure qu'on n'a pas trouvée ne s'invente pas.
3. ==Le français==, écrit sur cette tournure.
4. ==Ce qui est de nous se dit== : la glose nomme ce que le témoin porte, ce que la
   tournure doit à un autre verset, et ce que nous restituons.

**Ce que ça change dans la phrase :**

| au lieu de | l'hébreu fait |
|---|---|
| une subordonnée | des verbes qui s'enchaînent : « et il se leva, et il alla » |
| « elle vit que… » | « elle leva ses yeux, et elle vit, et voici » |
| un sentiment nommé | un corps qui agit : le **lév** a mal, la **nèfèsh** désire |
| une cause abstraite | une main : « c'est de notre main que cela est venu » |
| un état | une fonction, un lieu, une **bəřīth** tenue ou délaissée |
| une idée dite une fois | la même chose dite deux fois, en parallèle |

**Ce que la méthode ne permet pas, et qui dépend du témoin :**

- ==Un livre en hébreu ou en araméen== : la tournure est dans le verset. On la garde,
  on n'en met pas une autre à la place, même plus belle.
- ==Un livre écrit en grec== — les Lettres, les *Bəsōřōth* : le grec est le texte même,
  non une copie. On cherche la pensée hébraïque sous ses mots, et le corps ne dit
  rien que le grec ne dise.
- ==Un livre dont l'original est perdu, ou n'est pas sûr== — *Tōlədōth*, le *Ḥăzōn
  ʾAvřāhām* : on restitue, et la feuille d'introduction le dit au lecteur.

==Une tournure retrouvée n'est jamais présentée comme un texte attesté.== Que la
Bible dise ailleurs « le malheur ne sort pas de la poussière » (*Job* 5:6) prouve
qu'un Hébreu pouvait le dire, non que ce livre l'ait dit.

**Avant de demander à l'auteur de trancher**, on lui donne le contexte entier : la
scène, le témoin traduit mot à mot, notre verset, la proposition et sa raison.

---

## 5. CE QUI DISTINGUE L'ÊTRE HUMAIN DE L'ANIMAL

Point capital pour tout le reste de la Bible :

- **Le Nefesh** (*nefesh ḥayah*) — commun à l'être humain ET à tous les animaux. Ce n'est pas ce qui distingue l'homme.
- **Le Tselem** (*tselem elohim*) — exclusif à l'être humain. C'est le mandat de représentant fonctionnel d'Elohim sur la Terre. Ce qui distingue l'homme de l'animal n'est pas son âme (catégorie grecque) mais sa **fonction cosmique de vice-roi**.

---

## 6. LA STRUCTURE COSMOLOGIQUE HÉBRAÏQUE

Pour comprendre et traduire correctement tout le texte.

### 6.1 Ce que décrit cette section — et ce qu'elle ne décrit pas

**Le cosmos est un Temple.** Le §1 le pose comme principe fondateur : *le cosmos
hébreu n'est pas une usine, c'est un Temple*. Ce qui suit décrit donc ==les zones
d'un édifice==, non les étages d'un immeuble — et la différence commande tout le
reste.

Un étage se compte. Une zone de Temple, non : elle se définit par ==ce qu'on y
accède à faire==, et par ce qu'il faut être pour y tenir. Le parvis, le Lieu
Saint et le Saint des Saints ne sont pas trois hauteurs, ce sont trois régimes
de proximité.

**Ce qui gradue les zones est le kavod.** Le §3.2 le donne : de *kaved* (כָּבֵד),
==être lourd, peser==. La **kavod** de **YHWH** est la densité de sa présence.
La structure cosmique est donc ==un gradient de densité==, et non une distance.

**Pourquoi ce gradient est structurellement nécessaire.** *Exode* 33:20 en donne
la raison sans détour : *l'homme ne peut me voir et vivre*. Un contact non
médiatisé entre des réalités d'intensité radicalement différente ==détruit ce qui
est le moins dense==. La stratification n'est donc pas une hiérarchie de dignité
— catégorie grecque —, c'est ==une architecture de médiation== : ce qui rend la
relation possible sans destruction.

**Le raqia fait pour le cosmos ce que le parokhet fait pour le Bayit.** Ce n'est
pas une cloison entre deux pièces : c'est ==une interface qui gère une transition
de densité==. Même fonction, deux échelles — parce que c'est le même édifice.

L'homologie n'est pas une image, et elle est ==déjà dans le corpus verrouillé== :
la table des motifs de *Toledot Adam ve-Ḥawwah* inscrit ==Eden = Saint des
Saints== d'après *Jubilés* 8:19.

### 6.2 Les zones

**En bas** — la Terre (*eretz*) — le sol habitable, posé sur les eaux primordiales souterraines (*tehom*). Plus bas encore, le **Sheʾol** — le domaine des morts dans le silence et l'attente, où descend tout mort (introduit en *Toledot Adam ve-Ḥawwah*).

**Au milieu** — l'espace habitable — l'atmosphère dans laquelle vivent les hommes et les créatures ailées.

**Au-dessus** — la Voûte (*raqia*) / les Cieux (*shamayim*) — surface solide qui sépare l'espace habitable des eaux supérieures. Dans la Voûte sont enchâssés les luminaires comme des lampes dans un plafond.

**Au-dessus de la Voûte** — les eaux supérieures — l'océan céleste retenu par la Voûte. Quand il pleut, ce sont ses écluses qui s'ouvrent (*Genèse* 7:11).

**Structure de gouvernance cosmique :**
- Les luminaires (*meʾorot*) gouvernent le temps — les domaines temporels
- L'être humain (*adam*) gouverne le vivant — les domaines vivants
- Ensemble ils couvrent la totalité de la gouvernance cosmique déléguée par Elohim

### 6.3 Ce que le gradient commande au traducteur

**On ne compte pas les Cieux.** Certains textes du Second Temple étagent le
**shamayim** et le chiffrent — trois, sept. ==Le chiffre n'entre pas au corps de
l'ONT.== Ce n'est pas un doute sur l'authenticité du témoin : c'est que le
compte est une ==spatialisation== — sept planètes, sept degrés de ziggurat —, et
que le §4.7 interdit d'importer une cosmologie extérieure. Rendre « le septième
firmament » installerait un modèle d'==ascension par échelons==, qui est
précisément la catégorie que le projet filtre.

**En revanche l'étagement lui-même se rend**, et pleinement : les zones, ce qui
les peuple, ce qu'il faut pour y tenir. C'est le gradient de **kavod**, et il est
hébreu. ==On rend ce que la zone fait, non le rang qu'elle occupe.==

**La médiation est descendante.** **YHWH** descend et *prend* — il n'y a pas
d'échelle à gravir. Le corpus l'a déjà tranché une fois : dans *Toledot*, c'est
la **merkavah** qui vient et Adam qui est emporté. Quand un texte paraît raconter
une montée, ==regarder qui agit== : dans le *Ḥazon Avraham*, Avraham tombe sans
souffle, un **malʾakh** est *envoyé* pour le relever, et les oiseaux entiers sont
le *véhicule* de la montée. Il ne gravit rien — il est porté. La forme est
ascensionnelle, la structure reste descendante, et c'est la structure qu'on rend.

**Un point signalé, non tranché.** *Shemey ha-shamayim* — « les Cieux des Cieux »
(*Deutéronome* 10:14 ; *1 Rois* 8:27) — a la forme du superlatif sémitique par
récursion, comme *Qodesh ha-Qodashim* et *Shir Hashirim* : non pas un Ciel de
plus au-dessus des Cieux, mais ==le shamayim à son degré irréductible==. L'usage
appuie fortement cette lecture — en *1 Rois* 8:27 la phrase sert à dire que
même l'extrême ne peut contenir **YHWH**, ce qui est un argument de transcendance
et non de cartographie. Mais d'autres traditions y lisent une région distincte.
Le §4.11 s'applique : ==on restitue l'ambiguïté, on ne la résout pas==.

### 6.4 Pourquoi cette section a été réécrite — 30 août 2026

Elle ne portait que les zones, décrites ==dans l'espace== : en bas, au milieu,
au-dessus. Rien de faux, et rien qui dise de quel édifice ce sont les parties.
Le §1 déclarait le Temple ; le §6 en énumérait le mobilier sans nommer le
bâtiment.

Personne ne l'avait vu parce que ==aucun texte écrit jusque-là n'avait eu à
traverser le gradient==. Le *Ḥazon Avraham* est le premier, et il n'a pas créé
le problème : il l'a rendu visible.

C'est la forme exacte du §2.9 — une chose que le projet savait, appliquait, et
n'avait jamais écrite, donc que rien ne pouvait contredire visiblement. Et c'est
aussi la forme de l'erreur qui l'a précédée : la question avait d'abord été posée
en ==« combien de cieux ? »==, c'est-à-dire déjà en escalier. Une question qui
compte porte sa réponse grecque dans sa formulation.

---

## 7. PASSAGES À TRAITER OBLIGATOIREMENT AVEC L'AUTEUR

Ces passages introduisent des concepts nouveaux majeurs ou des décisions qui engagent tout le projet. Claude Code ne doit pas les traiter en autonomie.

### PRIORITÉ ABSOLUE

***Genèse* 2:4-25** — Le second récit de création
- Introduction de *YHWH Elohim* — décision capitale sur le Nom divin
- *Yatsar* vs *bara* — la création matérielle de l'homme
- L'Eden comme Temple cosmique
- La femme — *isha* et *ish*, *ezer kenegdo*
- Le premier mariage comme union fonctionnelle

***Bereshit* 3** — La rupture fonctionnelle
- Le serpent — *naḥash*
- La Chute comme dysfonction cosmique, pas comme péché moral
- Les malédictions comme réorganisations fonctionnelles

***Exode* 3:1-15** — Le Nom divin YHWH
- *Ehyeh asher ehyeh* — "Je suis ce que je suis / Je serai ce que je serai"
- Décision sur comment rendre YHWH dans tout l'ONT — **décision la plus importante du projet après Elohim**

***Shemot* 20 / *Devarim* 5** — Les Dix Paroles
- *Dibrot* — non pas "commandements" mais "paroles/déclarations"
- Chaque parole dans son contexte fonctionnel

***Tehilim*** — Registre poétique
- Le parallélisme hébraïque — règles de traduction spécifiques
- Le *lament* (*qinah*) — structure poétique de lamentation
- Premier Psaume à traiter ensemble pour établir les conventions poétiques

***Yeshayahu* 40-55** — Le Deutéro-Yeshayahu
- *Eved YHWH* — le Serviteur d'Elohim
- *Goʾel* — le Rédempteur fonctionnel

***Iyov*** — Le problème de la souffrance
- Le Conseil Divin (*ha-satan* comme fonction, pas comme nom propre)
- Le tourbillon — réponse d'Elohim

### PRIORITÉ HAUTE

***Bereshit* 6-9** — Le déluge
- *Berit* — l'alliance comme structure fonctionnelle
- La géographie fonctionnelle du déluge

***Bereshit* 12, 15, 17** — Avraham
- *Berit* — développement de l'alliance
- *Emunah* — la foi comme fidélité fonctionnelle (non pas croyance intellectuelle)

***Vayiqra*** — Le système sacrificiel
- Tout le vocabulaire du sacrifice comme système fonctionnel
- *Kafar* — l'expiation fonctionnelle

### BRIT HADASHAH — PRIORITÉ ABSOLUE

***Yohanan* 1:1-18** — Le Prologue
- *En arkhē ēn ho Logos* : lire *Logos* comme **davar** (Bereshit 1), non comme le *Logos* de Philon d'Alexandrie — décision terminologique capitale pour tout Yohanan

***Gevurot ha-Neviʾim* 2** — La Pentecôte
- Le *ruaḥ* sur les disciples : écho direct de *Genèse* 1:2 et 2:7 — décision terminologique sur la continuité cosmique

**Les *Igerot* de Shaul** — *Tsedaqah* et *emunah*
- Toutes les traductions existantes rendent *tsedaqah* par "justice" ou "justification" (catégorie grecque *dikaiosunē*) — l'ONT maintient **tsedaqah** intraduisible. Décision terminologique à confirmer systématiquement.

***Igeret ha-Ivrim*** — Lettre aux Hébreux
- Entièrement construite sur le système de *Vayiqra* — ne pas traiter avant que *Vayiqra* soit fondé
- *Kafar* / *kippurim* — l'expiation fonctionnelle au centre de l'argumentation

***Maḥazeh Yohanan*** — Apocalypse
- Dense en références à Yehezqel, Daniel et Ḥanokh — ne pas traiter avant que ces textes soient au moins partiellement fondés dans l'ONT
- Le Conseil Divin, les quatre vivants (*ḥayot*), la *kavod* de YHWH — vocabulaire déjà posé mais à réactiver dans ce registre

---

## 8. PASSAGES QUE CLAUDE CODE PEUT TRAITER EN AUTONOMIE

Ces passages utilisent le vocabulaire déjà fixé dans des contextes déjà traités.

### AUTONOMIE COMPLÈTE

- **Les généalogies** (*Bereshit* 5, 10, 11, 36, etc.) — formules répétitives, vocabulaire fixé
- **Les récits narratifs post-*Bereshit* 3** qui réutilisent le vocabulaire déjà posé
- **Les formules de bénédiction** (*barakh*) — vocabulaire fixé
- **Les formules d'alliance répétitives** une fois *berit* traité avec l'auteur
- **Les récits de déplacement et d'installation** — *va'yiqra*, *va'yelekh*, etc.

### AUTONOMIE AVEC PRUDENCE

Traiter en autonomie mais signaler à l'auteur tout mot nouveau ou décision conceptuelle rencontrée :
- ***Mishlei*** — sagesse fonctionnelle, une fois le registre établi
- ***Ruth* et *Esther*** — récits narratifs avec vocabulaire connu
- **Les récits des *Melakhim*** — narratifs, mais signaler tout nouveau terme royal ou institutionnel

---

## 9. MARCHE À SUIVRE POUR CHAQUE VERSET

### Étape 1 — Identifier les mots clés
Repérer dans le texte hébreu :
- Les mots du glossaire fixé (section 3)
- Les mots nouveaux non encore traités
- Les figures de style hébraïques (mérisme, parallélisme, chiasme, ellipse)

### Étape 2 — Vérifier le contexte
- Est-ce que ce passage renvoie à une cosmologie voisine à démythologiser ?
- Est-ce qu'un mot nouveau est porteur d'un concept fondamental ?
- Y a-t-il un changement de verbe significatif (*bara* vs *asah* vs *yatsar*) ?
- Que montre le manuscrit ?

**On regarde le manuscrit avant de traduire.** Décision de l'auteur du 1er janvier 2027 :
*« gardons les et ajoutons ce type de support du coup à nos futurs traductions »*. Une commande, avant d'écrire une unité, puis
pour chaque verset où quelque chose se joue :

    uv run scripts/manuscripts.py Gen 20:1      l'hébreu et l'araméen
    uv run scripts/manuscripts.py Jn 1:18       le grec de la Berit Hadashah

Elle donne la page du codex de Leningrad, en blanc sur noir, l'adresse de la page
du codex d'Alep quand il l'a gardée, et tout ce que les rouleaux du désert de Juda
portent de ce verset, avec ==les blancs du scribe==, ses ajouts, ses ratures, et ==ce
qui est perdu==. Pour *Ésaïe*, elle ajoute la colonne du grand rouleau de Qumrân. Les
images vivent dans `~/ONTBible/manuscrits/`, hors du dépôt (`sources/README.md`).

Pour le grec, elle donne lettre à lettre les papyrus et les grands codex jusqu'au
VIe siècle, ce que la première main avait écrit et ce qu'un correcteur a changé, avec
l'adresse de chaque photo.

Ce qu'on y cherche : les blancs, les mots que le scribe a écrits autrement, ce qu'il
a corrigé, ce que les rouleaux anciens ne disent pas comme le codex. Ce qui change
la lecture se dit dans la glose ou la fiche, avec le manuscrit nommé. ==Un blanc
relevé dans le codex de Leningrad ne vaut que pour lui== : on a écrit « aucun blanc »
en *Ésaïe* 9 sur sa seule foi, et le grand rouleau en a quatre.

**Un passage se juge au bloc, jamais au numéro de verset** — remarque de l'auteur du
même jour : dire qu'un témoin cite la lumière d'*Ésaïe* 9 « mais pas l'enfant »
pose entre eux une cloison étanche que l'ontologie hébraïque antique ne connaît pas.
Les numéros sont tardifs ; un texte se nomme par ses premiers mots. Pour dire ce
qu'un témoin appelle en citant, on regarde le bloc entre deux blancs et ce qui
enchaîne les phrases (*kī*, *lākhén*). On dit alors que la suite ==est appelée==,
non que le témoin en a voulu chaque ligne.

### Étape 3 — Forger la traduction
- La méthode ONT (§4.18) : partir du témoin, chercher la tournure hébraïque, écrire le français sur elle
- Corps du texte : fidèle à l'hébreu, sobre, sans interpolation
- Gloses : explicitation de l'implicite hébreu — jamais d'invention
- Termes hébreux : (translittération / הָעִבְרִית)
- Forme : les versets regroupés en paragraphes de sens dès l'écriture, aux blancs du scribe puis au sens (§2.3) — jamais une passe après coup

### Étape 4 — Vérifier la cohérence
- La traduction est-elle cohérente avec le glossaire ?
- Les formules fixes sont-elles respectées ?
- Le lecteur occidental comprend-il sans connaître l'hébreu ?

### Étape 5 — Noter ce qu'on a remarqué

**Décision de l'auteur du 1er janvier 2027** : *« tout ce que tu remarques, tous les
commentaires que tu me fais pendant le process, les choses que tu vois qui te trigger
etc… note TOUT dans KB »*. Ce qu'on dit en travaillant et qu'on n'écrit pas est perdu.

Toute remarque faite en chemin devient une ==observation== dans
`knowledge/observations.json`, ==dans le travail même qui l'a fait naître== : un mot qui
surprend, ce qu'un scribe a corrigé, deux versets qui se répondent, une erreur de
l'assistant et ce qu'elle apprend, une question restée ouverte. La forme est dans
`knowledge/README.md`, « Une observation ». Chacune dit son verset ou son fichier, et
==ce qui a été vérifié et ce qui ne l'a pas été==.

Ce qui touche à l'atelier ou à la personne de l'auteur va dans
`knowledge/observations-privees.json`, qui n'existe que dans le dépôt privé.

---

## 10. CE QUE L'ONT N'EST PAS

- Ce n'est pas une traduction littéraliste mot à mot
- Ce n'est pas une paraphrase libre
- Ce n'est pas une traduction confessionnelle (ni protestante, ni catholique, ni juive)
- Ce n'est pas une réfutation d'autres traductions — l'ONT affirme, il ne polémique pas
- Ce n'est pas une imposition de théologie moderne sur le texte ancien

L'ONT est une restitution de ce que le texte hébreu disait à ses lecteurs originaux — en rendant visible pour le lecteur français ce qui était invisible parce qu'implicite.

---

## 11. ORDRE CANONIQUE DES LIVRES DANS CHAQUE MODE

→ Voir **`corpus-order.md`** à la racine du projet : numérotation globale 01-70, ordre détaillé par mode, structure des Igerot (fracture du Ḥurban), note sur *Tsavaʾat Lévi*.

---

## 12. FONDATIONS DE RÉFÉRENCE

Les Fondations verrouillées sont la référence stylistique et terminologique absolue de l'ONT. Consulter ces fichiers pour vérifier la cohérence de toute nouvelle traduction.

**Deux états, deux dossiers — le flux de validation.** Un texte vit d'abord dans
`corpus/drafts/` tant qu'il porte la mention « à valider » (rédigé, en attente de la
relecture de l'auteur — voir §7). `corpus/drafts/` **miroite exactement**
l'arborescence de `corpus/locked/` (même chemin *Kenesset → mode → livre*), afin qu'une
validation soit un simple déplacement vers le chemin identique. Quand l'auteur
valide, le fichier **passe de `corpus/drafts/` au chemin identique dans `corpus/locked/`**,
et son pied passe de « à valider » à « Version X — verrouillée ». Seuls les
fichiers de `corpus/locked/` font **référence** au sens du §12 : c'est sur eux qu'on
aligne une traduction nouvelle.

**Les notes de fin quittent le texte à la sortie de l'atelier — décision de
l'auteur du 30 décembre 2026.** Les notes de fin (« Décisions terminologiques »,
« Notes de la ḥuqqāh ») servent à écrire. Un texte les garde tant qu'il est à
l'atelier (`in-writing/`), et les perd quand il passe en draft ou en locked.

- ==Une copie complète est gardée d'abord==, notes comprises, dans `archive/` du
  dépôt privé : `<id>/<date>-<état>.md`. Une note d'atelier peut nommer ce qui
  n'est pas public.
- ==Ce qui relie le texte au corpus reste== : « Ce que la ḥuqqāh engage dans le
  corpus », « Ancrages », « Parallèles bibliques », et la ligne d'état.
- `scripts/end_notes.py --strip … --archive …` fait le geste, et la CI lance le
  contrôle.

**Les textes vivent sous `corpus/` depuis le 31 décembre 2026**, décisions de
l'auteur du 10 et du 24 décembre : une recherche dans le texte ne ramasse plus les
outils ni les sources, et un dossier qui n'est pas en hébreu porte un nom anglais.
`brouillons` s'appelle donc `drafts`. Les ḥuqqot suivent le même rangement, dans
leur propre dossier, à côté :

    corpus/in-writing/    l'atelier — ici, le squelette des livres
    corpus/drafts/        rédigé, à valider — publié, marqué « brouillon »
    corpus/locked/        verrouillé — la référence
    huqqot/{in-writing,drafts,locked}/

**Mais `drafts/` voyage, et ce document a longtemps dit le contraire.**
Corrigé le 9 septembre 2026, après que l'auteur eut remarqué que ==ses parashiot
en brouillon paraissaient dans l'app==. Vérification faite dans le code plutôt
que dans cette page :

    pipeline/src/config.rs
    pub const TREES: [(&str, &str); 2] = [("locked", "locked"), ("brouillon", "brouillons")];   (le 9 septembre)

Le pipeline lit ==les deux arbres== et les émet tous deux, en marquant chaque
unité d'un drapeau `locked`. `dist/books/bereshit.json` contient bien *Bereshit*
1, 2, 7, 13, 14 et 19, qui sont tous en brouillon.

==La validation n'est donc pas une barrière de publication.== C'est une
==déclaration d'état== : elle dit que l'auteur a relu, et elle fait de l'unité
une référence pour les suivantes. Ce qui voyage voyage dès qu'il est écrit.

**Ce qui ne voyage pas** : `context/`, `sessions/`, `scripts/` — et tout ce qui
n'entre dans aucun livre. C'est le cas des **ḥuqqot** au 9 septembre 2026 :
elles vivaient dans `brouillons/chuqqot/`, mais ==le pipeline organise par livre==
et elles n'en sont pas un. `dist/books/` n'en porte aucune, et le seul écho du
mot au manifeste est `stats/unusedEntries: ḥuqqah`. ==Leur chemin d'émission
reste à écrire==, et c'est ce que la décision du 9 septembre demande à
`ONTBibleApp`.

**Les ḥuqqot ont leur propre arbre depuis le 16 décembre 2026**, décision de
l'auteur : *« je veux que le dossier chuqqot bientôt huqqot soit au même niveau
que corpus, et que donc il y ait dedans in-writing, brouillons et locked. Comme
pour le corpus, ce qui est en in-writing est accessible à ceux qui ont
l'entitlement atelier. Et pour l'instant toutes les huqqot sont en atelier. »*

    huqqot/in-writing/    l'atelier — dans le dépôt privé seulement
    huqqot/drafts/        public
    huqqot/locked/        public — seul le verrouillé est publié (9 septembre)

Le dossier `brouillons/chuqqot/` a donc quitté le vault public : ses textes sont
dans `huqqot/in-writing/` du dépôt privé. Le nom de dossier est en ASCII, comme
tout identifiant. Le pipeline apprend `huqqot/` (session iOS) ; d'ici là, il
lit l'ancien chemin et n'y trouve rien, ce qui ne retire rien à aucun lecteur,
puisqu'aucune ḥuqqah n'est verrouillée. ==L'historique git garde ce qui a été
public== : seule une réécriture l'effacerait, et elle n'est pas demandée.

**Chapitres actuellement en `corpus/drafts/`** (non encore verrouillés — pour ceux-ci, lire `corpus/drafts/…` et non `corpus/locked/…`, malgré les chemins de la liste ci-dessous) : *Bereshit* 1, 2, 7, 13, 14 (en révision ; *Bereshit* 2 et 7 attendent le traitement §7 de la *Neshamah*), *Bereshit* 19 (à valider), et depuis le 31 décembre 2026 les trois livres récrits dans la méthode ONT (§4.18) : *Toledot Adam ve-Ḥawwah*, *Sefar Gibbaraya* et *Ḥazon Avraham* 1 à 3. Les deux premiers étaient verrouillés ; ils le redeviendront quand l'auteur les aura relus.

- **Bereshit 1** (Genèse 1:1 — 2:3) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-1.md` — référence fondatrice : toutes les conventions typographiques, le glossaire en action, les formules fixes. Toute traduction doit être cohérente avec elle.
- **Bereshit 2** (Genèse 2:4-25) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-2.md` — introduction de YHWH Elohim, *yatsar*, l'Eden comme Temple, *isha* / *ish*, *ezer kenegdo*, la *neshamah*.
- **Bereshit 3** (Genèse 3) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-3.md` — la rupture fonctionnelle, le *naḥash*, les réorganisations cosmiques, *itsavon*, *arur*.
- **Bereshit 4** (Genèse 4) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-4.md` — Qayin et Hevel, *minḥah*, *ḥattat*, *arur*, la ligne de Qayin.
- **Bereshit 5** (Genèse 5) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-5.md` — généalogie d'Adam à Noaḥ, *toledot*, *hithalekh*, Ḥanokh.
- **Bereshit 6** (Genèse 6) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-6.md` — les Nefilim, la *berit* inaugurale, l'arche (*tevah*).
- **Bereshit 7** (Genèse 7-8) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-7.md` — le déluge, décréation et re-création, *tahor/lo tahor*, *olah*, *qallel*, *kavod*.
- **Bereshit 8** (Genèse 9:1-17) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-8.md` — la re-création après le *mabbul*, la *berit* noachide, *adam* intraduisible à partir d'ici, *olam*. (L'*olah* de Noaḥ, Gn 8:20, est traitée en Bereshit 7, qui couvre Gn 7-8.)
- **Bereshit 9** (Genèse 9:18-29) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-9.md` — l'incident de la vigne, *ish haʾadamah*, *galah*, *arur* sur Kenaʿan, dotations de Shem et Yafet, *shakan* (ambiguïté du sujet maintenue).
- **Bereshit 10** (Genèse 10:1-32) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-10.md` — table des nations, *toledot* des fils de Noaḥ, Nimrod (*gibor*, écho des Nefilim), *mamlakhah*, *lifnei YHWH* (ambiguïté maintenue), Ever / *ivri*, Peleg / *palag*.
- **Bereshit 11** (Genèse 11:1-32) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-11.md` — tour de Bavel, *safah* / *balal* / Bavel (polémique étymologique contre Bab-ilim), *hadal* vs *shavat*, toledot de Shem jusqu'à Teraḥ, *aqarah* (stérilité de Sarai), Haran le fils (הָרָן, he) / Ḥaran la ville (חָרָן, het) — deux **Shem** que l'hébreu n'a jamais confondus, séparés le 10 septembre 2026. Cette ligne disait « homonymie délibérée » : l'homonymie n'était pas dans le texte, elle était dans notre translittération (§2.9).
- **Bereshit 12** (Genèse 12:1-20) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-12.md` — *lekh-lekha* (ambiguïté maintenue), promesse à Avraham, *vayera* (mode de la révélation aux patriarches), *zera* (premier emploi dans la promesse), *niverekhu* (passif ou réflexif — ambiguïté maintenue), descente en Égypte, *negaʿim* (écho de Shemot).
- **Bereshit 13** (Genèse 13:1-18) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-13.md` — retour au Négev et à Bet-El, séparation d'Avram et Lot, *riv* (conflit pastoral), *kikar* (bassin du Yarden), *miqqedem* (mouvement vers l'orient comme éloignement fonctionnel), renouvellement de la promesse aux quatre horizons, *hithalekh baʾarets*, Ḥevron comme premier ancrage durable.
- **Bereshit 14** (Genèse 14:1-24) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-14.md` — guerre des rois, capture et délivrance de Lot, Malki-tsedeq roi-**kohen** de Shalem, **ʾEl ʿElyon** (premier emploi — intraduisible), **kohen** (intraduisible dès ici), *tsedeq* (l'ordre juste), *qoneh shamayim waʾarets*, *ha-ivri* (double étymologie maintenue), *baʿalei berit*, *maʿaser* (ambiguïté du sujet maintenue), identification **YHWH**-**ʾEl ʿElyon** par Avram (v.22).
- **Bereshit 15** (Genèse 15:1-21) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-15.md` — *berit bein habetarim*, **ʾemunah** (intraduisible — verbe *heʾemin* rendu "**ʾemuna**"), **tsedaqah** (premier emploi — forme nominale de *tsedeq*), **tsadiq** (déjà posé en Genèse 6:9), *maḥazeh* (vision intérieure, distinct de *vayera*), *tardemah* (écho délibéré de Genèse 2:21), *ger* (premier emploi — étranger résident sans droits), *ʿawon* (premier emploi — torsion structurelle, distinct de *ḥata* et *ra*), *berit* unilatérale confirmée (seul **YHWH** passe entre les morceaux), prophétie de l'exil et ambiguïté 400 ans / quatrième génération maintenue.
- **Bereshit 16** (Genèse 16:1-16) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-16.md` — **malʾakh** **YHWH** (premier emploi — intraduisible, ambiguïté délibérée entre le **malʾakh** et **YHWH** maintenue), **ʾEl Roʾi** (premier emploi — unique dans toute la Bible, donné par Hagar), Hagar (*ger* sans droits — première occurrence d'un personnage non-hébreu central), Ishmaʿel ("El entend"), Beer-laḥai-roi, *shifḥah* vs *amah*, ambiguïté de *aḥarei roʾi* (v.13b — trois lectures maintenues sans résolution).
- **Bereshit 17** (Genèse 17:1-27) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-17.md` — **ʾEl Shaddai** (premier emploi — accompagne les moments où **YHWH** accomplit l'impossible humain), **milah** (premier emploi — l'inscription covenantale dans la chair), **ʿorlah** / **ʿarel** (premier emploi — portée métaphorique large : cœur, lèvres, fruit), **goyim** / **goy** (actif dans la promesse : *av hamon goyim*), Avram → Avraham / Sarai → Sarah (reformulation des **Shem** covenantaux : possessif particulier → souverain universel), *tamim* = "intègre" (cohérence avec Noaḥ en *Genèse* 6:9), *karet* (retranchement du peuple — sanction la plus grave du droit divin), formule covenantale *lihyot lekha l'Elohim* (v.7 — le nom cosmique comme engagement de relation personnelle).
- **Bereshit 18** (Genèse 18:1-33) → `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-18.md` — **mishpat** / **mishpatim** (premier emploi — l'acte de jugement concret dans l'ordre cosmique ; *tsedaqah umishpat* posé en v.19), **rashaʿ** / **reshaʿim** (premier emploi — opposé fonctionnel de **tsadiq**, paire constitutive du droit divin hébraïque), **shofet** / **shoftim** (premier emploi — même racine que **mishpat** ; *shofet kol haʾarets* titre de souveraineté cosmique universelle ; écho vers le livre *Shoftim*), ambiguïté des trois **ʾish** maintenue (jamais nommés **malʾakhim** dans ce texte — titre donné seulement en *Genèse* 19:1), *zeʿaqah* (cri judiciaire de l'opprimé — déclenche la descente du **mishpat**), intercession 50→10 (Avraham demande un **mishpat** complet, non sa suspension).

---

## 13. CHANTIERS DE BALISAGE — CE QUI A ÉTÉ TRANCHÉ

*Relevé par le pipeline de La Bible ONT (`/Users/gloiiire_/ONTBible/ONTBibleApp`), qui contrôle à chaque construction que tout `**terme**` a bien son entrée de glossaire. Le rapport complet vit dans `dist/report.md` de ce dépôt.*

**Aucun chantier n'est ouvert au 25 août 2026.** Cette section garde ce qui a été tranché et pourquoi — y compris quand le relevé qui ouvrait le chantier s'est révélé faux. Quand le pipeline en signalera de nouveaux, les ajouter ici sous la même forme : le terme, l'issue, et ce que la décision a coûté ou révélé.

### 13.1 Les sept termes — soldés le 25 août 2026

Sept termes étaient écrits `**...**`, donc **déclarés intraduisibles**, sans entrée au §3 : dans l'app, le mot s'affichait en or, le lecteur le touchait, et il n'y avait pas de fiche. Les sept sont réglés.

| terme | issue |
|---|---|
| `tsadiqim` | forme dérivée de **tsadiq** — rattachée à sa puce, retombe sur `lexique/tsadiq.md` |
| `nashim` | forme dérivée d'**ʾishah** (pluriel absolu, à côté de `neshei`) |
| `tsedaqah umishpat` | construit apparié, déclaré sous **tsedaqah** comme **yirat YHWH** sous **yirah** |
| `Tov vara` | construit de l'arbre (*Genèse* 2:9), déclaré sous **tov** — les deux graphies, il ouvre parfois la phrase |
| `shaliachim` | **faute d'orthographe**, pas un arbitrage : le §2.5 fixe `shliḥim`. Deux occurrences corrigées |
| `ḥataʾah` | issue A, et elle a entraîné **toute la famille** : voir ci-dessous |
| `shifḥah` | issue A — entrée au §2.5 et au §3.2, fiche écrite. Voir ci-dessous |

**La question posée sur `shifḥah` était incomplète, et il faut le noter.** Le §13 le donnait pour une occurrence isolée dans un titre. En ouvrant le chapitre, le pied verrouillé de *Bereshit* 16 portait la décision **inverse** — « traduit "servante" avec niveau 3 » — et le corps s'y tenait sur huit occurrences. Le titre contredisait son propre chapitre. L'auteur a maintenu l'intraduisible en connaissance de la reprise que cela demandait. *Un relevé qui compte les balises ne voit pas les décisions déjà prises autour d'elles.*

**`ḥataʾah` a entraîné sa racine entière.** Lui écrire une entrée posait la question de *ḥata* (« dévier ») et *ḥattat* (« la déviation »), tous deux traduits : garder un mot en hébreu et ses voisins en français aurait été le vrai défaut. L'auteur a tranché pour l'hébreu entier, ==verbe compris== — **ḥataʾ** est le premier verbe intraduisible de l'ONT, et la décision a été prise en connaissance du précédent qu'elle ouvre.

**Réglé le 20 août 2026 — `Nefilim`, `gibbor` / `gibborim` / `gibor`.** Issue A
pour les trois : ce sont de vrais intraduisibles, désormais au §2.5 et au §3.3.
*Nefilim* n'était pas dans cette liste — il était nu dans le texte, donc muet.
La décision de traduction que le §6 gardait en priorité haute est prise, et elle
ne fait qu'inscrire ce que la glose de *Genèse* 6:4 tenait déjà : l'ambiguïté
de *napal* est maintenue, et « géants » est écarté.

### 13.2 Les « vingt-deux marqueurs déséquilibrés » n'existaient pas

Cette section annonçait vingt-deux `**` ouverts sans être refermés dans les pieds de *Bereshit* 15 à 19. **Le compte était faux, et la façon dont il l'était vaut mieux que le compte.**

Il était relevé **par ligne**. Or un `**...**` enjambe légitimement un retour à la ligne : un paragraphe dont le gras s'ouvre à la fin d'une ligne et se ferme au début de la suivante donne deux lignes « impaires » et n'a aucun défaut. Mesuré **par paragraphe** — l'unité réelle du balisage —, il en restait ==deux==, non vingt-deux.

Les deux étaient réels, et corrigés le 25 août :

- *Bereshit* 16 — `**Avertissement : ` ouvrait un gras d'emphase jamais fermé, dans une puce déjà en italique. Le §2.5 interdit le gras d'insistance partout, notes comprises : passé en `==Avertissement==` ;
- *Bereshit* 17 — ses huit puces s'écrivaient `***Terme*`, un gras ouvert autour d'une italique et jamais refermé, plus un `**arel*` malformé. Normalisées sur la convention de *Bereshit* 16 : tête de puce en `==...==`, la marque d'apparat du §2.5 bis.

Le balayage a ensuite été repassé sur **tout** `locked/`, `brouillons/` et `in-writing/`, et non sur les seuls *Bereshit* 15-19 que cette section regardait : zéro paragraphe déséquilibré.

**Ce qui reste instructif ici n'est pas le compte, c'est l'instrument.** Un relevé par ligne produit un nombre bien formé, aligné, crédible — et il mesurait autre chose que la question posée. C'est le motif que le journal de `SYNCHRONISATION.md` a nommé le même jour : *le format de sortie survit à l'absence de mesure*, et *un instrument se valide sur un cas dont on connaît la réponse, jamais sur celui qu'on étudie*.

### 13.3 Déjà fait — ne pas refaire

Onze balises `**...**` posées pour insister, et non pour déclarer un intraduisible, ont été converties en `==...==` le 12 août 2026 : `« Jour »`, `« Nuit »`, `« Cieux »`, `« Mers »`, `« Terre »` (*Bereshit* 1), `Ḥawwah` (3:20), `Noaḥ` (5:29), `Sarah` (17:15), et trois métadonnées d'apparat dans *Bereshit* 19.
