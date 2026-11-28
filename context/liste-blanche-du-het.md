# La liste blanche du het — matériau pour la passe `ch` → `ḥ`

*Relevé du 28 novembre 2026, par la session du vault. ==Ce document est un
matériau, non une convention== : il ne décide rien, il range des preuves. La
règle appartient à l'auteur, et la passe attend que le slug du pipeline garde
le point souscrit.*

---

## Pourquoi une liste et jamais un motif

Mesuré sur `locked/`, `brouillons/` et `lexique/` :

    formes marquées portant « ch »     2905 occurrences · 561 formes
    mots français portant « ch »       2662 occurrences ·  99 formes

==Le même ordre de grandeur.== « chose » paraît 746 fois, « chapitre » 241,
« chaque » 167, « chair » 106. Un remplacement au motif les emporterait, et
c'est la faute du 8 septembre — ==une liste blanche protège de ce qu'elle
exclut, jamais de ce qu'elle inclut==.

**Et le contrôle qui décide est le même qu'alors** : regarder l'hébreu du mot
avant de changer sa translittération. Chaque forme ci-dessous porte donc
l'hébreu qui l'atteste, ou se déclare sans preuve.

## Le bloquant, à lever avant toute conversion

`slugify` décompose en NFD et retire les marques combinantes, donc `ḥ` (U+1E25)
devient `h`. ==Trois paires de fiches se percutent alors==, et chacune oppose un
he à un het :

    haran    Haran  2039    הָרָן    ·  Charan 2771 a  חָרָן
    ham      Ham    1990    הָם      ·  Cham   2526    חָם
    hayah    hayah  1961    הָיָה    ·  chayah 2416 a  חַיָּה

C'est la conflation Haran/Charan du 8 septembre, ==recréée structurellement==.
Le précédent est dans `inline.rs` : les demi-anneaux sont gardés parce que
`malʾakh` et `malakh` tombaient sur la même clé. ==Le pipeline change d'abord.==

## 1 · À convertir — l'hébreu apparié porte un het

==Preuve pour chacune== : un niveau 3 du corpus ou la ligne Source de sa fiche.

**244 formes, 2302 occurrences.**

      245  Noach                      נֹחַ
      134  Ruach                      רוּחַ
      131  Cham                       חָם
      116  Terach                     תֶּרַח
       97  Chanokh                    חֲנוֹךְ
       62  Chavah                     חַוָּה
       56  shifchah                   שִׁפְחָה
       47  ʾechad                     לְבָשָׂר אֶחָד
       45  Nachor                     נָחוֹר
       38  chayah                     נֶפֶשׁ חַיָּה
       34  ruach                      רוּחַ
       33  chuqqah                    חֻקָּה
       32  Charan                     חָרָן
       31  chokhmah                   חָכְמָה
       29  chazaq                     חָזַק
       28  chattat                    חַטָּאת
       28  Chet                       חֵת
       28  Metoushelach               מְתוּשֶׁלַח
       25  Shemichazah                שמיחזה
       23  mizbeach                   מִזְבֵּחַ
       22  Chavilah                   חֲוִילָה
       21  Chivi                      הַחִוִּי
       20  laqach                     לָקַח
       20  Yitschaq                   יִצְחָק
       20  chataʾ                     חָטָא
       20  Shelach                    שֶׁלַח
       19  nacham                     נָחַם
       19  Chevron                    חֶבְרוֹן
       17  shalach                    שָׁלַח
       17  minchah                    מִנְחָה
       17  Chamati                    הַחֲמָתִי
       17  Chobabish                  חובבש
       16  Kelach                     כֶּלַח
       15  ve-Chavah                  תּוֹלְדוֹת אָדָם וְחַוָּה
       14  shaliach                   שָׁלִיחַ
       14  chesed                     חֶסֶד
       14  Chuqqah                    חֻקָּה
       14  chozeh                     חֹזֶה
       13  Mechouyael                 מְחוּיָאֵל
       12  chen                       חֵן
       12  tsachaq                    צָחַק
       11  Beer-lachai-roi            בְּאֵר לַחַי רֹאִי
       11  ʾachar                     אַחַר הַדְּבָרִים הָאֵלֶּה
       11  Naftuchim                  נַפְתֻּחִים
       11  Kasluchim                  כַּסְלֻחִים
       11  nuach                      נוּחַ
       11  chanakh                    חָנַךְ
       10  chamas                     חָמָס
       10  Chiddeqel                  חִדֶּקֶל
       10  chazah                     חָזָה
       10  yareach                    יָרֵחַ
       10  yachid                     יָחִיד
        9  vayiqqach                  וַיִּקַּח
        9  ʾachim                     אַנְשֵׁי אַחִים
        9  choshekh                   חֹשֶׁךְ
        9  chaqaq                     חָקַק
        8  hachayim                   עֵץ הַחַיִּים
        8  Chitti                     הַחִתִּי
        8  Rechovot-Ir                רְחֹבֹת עִיר
        7  chayat                     חַיַּת הַשָּׂדֶה
        7  chataʾah                   וְעַל מַמְלַכְתִּי חֲטָאָה גְדֹלָה
        7  Yericho                    יְרִיחוֹ
        7  ʾachat                     שָׂפָה אֶחָת
        7  Choul                      חוּל
        7  Mechouya                   מְחוּיָאֵל
        7  Chovah                     חוֹבָה
        7  ʾach                       אָח
        6  tachat                     תַּחַת הָעֵץ
        6  mishpechotam               מִשְׁפְּחֹתָם
        6  Chatsarmavet               חֲצַרְמָוֶת
        6  Chatsatson-Tamar           חַצְצֹן תָּמָר
        5  chai                       אֵם כָּל-חָי
        5  petach                     פֶּתַח-הָאֹהֶל
        5  ʾachi                      אֲחִי יֶפֶת הַגָּדוֹל
        5  Yerach                     יֶרַח
        5  koach                      לֹא-תֹסֵף תֵּת-כֹּחָהּ
        5  ʾacher                     זֶרַע אַחֵר
        5  chelmin                    חלמין
        5  meʾacharav                 וַתַּבֵּט אִשְׁתּוֹ מֵאַחֲרָיו
        5  yachdav                    לָשֶׁבֶת יַחְדָּו
        5  Chorim                     הַחֹרִים
        5  ʾachiv                     אָחִיו
        5  rachaf                     רָחַף
        4  hanachash                  הַנָּחָשׁ
        4  nechmad                    וְנֶחְמָד הָעֵץ לְהַשְׂכִּיל
        4  vayishtachu                וַיִּשְׁתַּחוּ אָרְצָה
        4  chamishim                  חֲמִשִּׁים צַדִּיקִים
        4  vayitschaq                 וַיִּצְחַק
        4  chamasi                    חֲמָסִי עָלֶיךָ
        4  mishpechot                 כֹּל מִשְׁפְּחֹת הָאֲדָמָה
        4  chemar                     חֵמָר
        4  chehel                     הִחִלָּם
        4  chul                       חוּל
        4  yerach                     יֶרַח
        4  haʾechad                   שֵׁם הָאֶחָד
        4  chatan                     חָתָן
        4  melach                     נְצִיב מֶלַח
        4  chaver                     חָבֵר
        4  ʾachareikhem               שָׁם יִדְבַּק אַחֲרֵיכֶם, *Jérémie* 42:16
        3  nishchatah                 וְהִנֵּה נִשְׁחָתָה
        3  chagorot                   חֲגֹרֹת
        3  vechai                     וָחַי לְעֹלָם
        3  chemʾah                    חֶמְאָה
        3  yachserun                  יַחְסְרוּן
        3  ʾashchit                   לֹא אַשְׁחִית
        3  yichar                     אַל-נָא יִחַר לַאדֹנָי
        3  Chen                       חֵן
        3  lechem                     לֶחֶם
        3  shachat                    שָׁחַת
        3  vattivrach                 וַתִּבְרַח
        3  acharei                    הֲגַם הֲלֹם רָאִיתִי אַחֲרֵי רֹאִי
        3  ʾachoti                    אֲחֹתִי אַתְּ
        3  vayachshevehah             וַיַּחְשְׁבֶהָ
        3  acharei-khen               וְגַם אַחֲרֵי-כֵן
        3  luach                      לוּחַ
        3  Gichon                     גִּיחוֹן
        3  vatanach                   וַתָּנַח
        3  challon                    חַלּוֹן
        3  manoach                    מָנוֹחַ
        3  charvu                     חָרְבוּ
        3  cheleq                     חֵלֶק
        3  chor                       חֹר
        3  metsach                    מֵצַח
        3  chamor                     חֲמוֹר
        3  peqach                     פְּקַח נָא אֶת עֵינָיו
        3  machah                     מָחָה
        3  chamesh                    חָמֵשׁ
        3  giach                      גִּיחַ
        2  ruachi                     רוּחִי
        2  machshevot                 מַחְשְׁבֹת לִבּוֹ
        2  vayinachem                 וַיִּנָּחֶם יְהוָה
        2  ʾemcheh                    אֶמְחֶה
        2  vatishshachet              וַתִּשָּׁחֵת הָאָרֶץ
        2  mashchitam                 מַשְׁחִיתָם
        2  lehachayot                 לְהַחֲיוֹת
        2  venifqechu                 וְנִפְקְחוּ עֵינֵיכֶם
        2  vatiqqach                  וַתִּקַּח
        2  vatipaqachna               וַתִּפָּקַחְנָה עֵינֵי שְׁנֵיהֶם
        2  leruach                    לְרוּחַ הַיּוֹם
        2  vayitchabeʾ                וַיִּתְחַבֵּא
        2  chavah                     חַוָּה
        2  keʾachad                   כְּאַחַד מִמֶּנּוּ
        2  vayeshalchehu              וַיְשַׁלְּחֵהוּ
        2  hacherev                   לַהַט הַחֶרֶב הַמִּתְהַפֶּכֶת
        2  kechom                     כְּחֹם הַיּוֹם
        2  yoqach-na                  יֻקַּח-נָא מְעַט-מַיִם
        2  urachutsu                  וּרַחֲצוּ רַגְלֵיכֶם
        2  pat-lechem                 פַּת-לֶחֶם
        2  qemach                     קֶמַח סֹלֶת
        2  chalav                     חָלָב
        2  ʾorach                     אֹרַח כַּנָּשִׁים
        2  vatitschaq                 וַתִּצְחַק
        2  vatekhachhesh              וַתְּכַחֵשׁ
        2  tsachaqt                   לֹא כִּי-צָחַקְתְּ
        2  leshalcham                 לְשַׁלְּחָם
        2  chalilah                   חָלִילָה לְּךָ
        2  vechitatekhem              וְחִתְּכֶם
        2  hachayah                   נֶפֶשׁ הַחַיָּה
        2  ʾachuzat                   אֲחֻזַּת עוֹלָם
        2  shifchati                  שִׁפְחָתִי
        2  becheiqekha                בְּחֵיקֶךָ
        2  borachat                   בֹּרַחַת
        2  khol-echav                 עַל-פְּנֵי כָל-אֶחָיו יִשְׁכֹּן
        2  vayeshallechu              וַיְשַׁלְּחוּ
        2  vayachel                   וַיָּחֶל
        2  ʾachoranit                 אֲחֹרַנִּית
        2  bamachazeh                 בַּמַּחֲזֶה
        2  hachutsah                  וַיּוֹצֵא אֹתוֹ הַחוּצָה
        2  chashekha                  חֲשֵׁכָה גְדֹלָה
        2  ʾachadim                   וּדְבָרִים אֲחָדִים
        2  chomer                     חֹמֶר
        2  vayachdelu                 וַיַּחְדְּלוּ
        2  shelach                    שֶׁלַח
        2  micheleihen                וּמֵחֶלְבֵהֶן
        2  minchato                   מִנְחָתוֹ
        2  vayichar                   וַיִּחַר
        2  nechoshet                  נְחֹשֶׁת
        2  lechaburati                לְחַבֻּרָתִי
        2  huchal                     הוּחַל לִקְרֹא
        2  yenachameinu               יְנַחֲמֵנוּ
        2  chabalaʾ                   חבלא
        2  siach                      שִׂיחַ הַשָּׂדֶה
        2  vayipach                   וַיִּפַּח
        2  vayatsmach                 וַיַּצְמַח
        2  chavilah                   אֶרֶץ חֲוִילָה
        2  bedolach                   בְּדֹלַח
        2  gichon                     גִּיחוֹן
        2  chiddeqel                  חִדֶּקֶל
        2  vayannichehhu              וַיַּנִּחֵהוּ
        2  urachatsu                  וְרַחֲצוּ רַגְלֵיכֶם
        2  barechov                   בָּרְחוֹב נָלִין
        2  hapetchah                  הַפֶּתְחָה
        2  achai                      אַל־נָא אַחַי
        2  hapatach                   וַיִּלְאוּ לִמְצֹא הַפָּתַח
        2  vayeshallechenu            וַיְשַׁלְּחֵנוּ יְהוָה
        2  kimtsacheq                 כִּמְצַחֵק
        2  hashachar                  וּכְמוֹ הַשַּׁחַר עָלָה
        2  bechemlat                  בְּחֶמְלַת יְהוָה עָלָיו
        2  acharekha                  אַל־תַּבִּיט אַחֲרֶיךָ
        2  chasdekha                  חַסְדְּךָ
        2  tsemach                    צֶמַח הָאֲדָמָה
        2  unechayeh                  וּנְחַיֶּה מֵאָבִינוּ זָרַע
        2  umachiti                   וּמָחִיתִי
        2  vechasor                   הָלוֹךְ וְחָסוֹר
        2  lemishpechoteihem          לְמִשְׁפְּחֹתֵיהֶם
        2  vayarach                   וַיָּרַח
        2  chom                       חֹם
        2  choref                     חֹרֶף
        2  batechilah                 בַּתְּחִלָּה
        2  shachet                    לִפְנֵי שַׁחֵת יְהוָה
        2  vayivchar-lo               וַיִּבְחַר-לוֹ לוֹט
        2  vechatahim                 וְחַטָּאִים
        2  ulerokhbach                לְאָרְכָּהּ וּלְרָחְבָּהּ
        2  chaMelah                   יָם הַמֶּלַח
        2  chanikh                    חֲנִיכָיו
        2  chut                       חוּט
        2  merachefet                 מְרַחֶפֶת
        2  chamishi                   יוֹם חֲמִישִׁי
        2  chayto-eretz               חַיְתוֹ-אֶרֶץ
        2  chakhmei                   חַכְמֵי לֵב
        2  chartumei                  חַרְטֻמֵּי מִצְרַיִם
        2  vehamilchamah              וְהַמִּלְחָמָה הִדְבִּיקָתְהוּ, *Juges* 20:42
        2  bekhoach                   כִּי לֹא בְכֹחַ יִגְבַּר אִישׁ
        2  chasdo                     גָּבַר חַסְדּוֹ
        2  beʾechav                   כִּי יְהוּדָה גָּבַר בְּאֶחָיו
        2  hayichyeh                  אִם יָמוּת גֶּבֶר הֲיִחְיֶה
        2  chalatseikha               אֱזָר נָא כְגֶבֶר חֲלָצֶיךָ
        2  benachalato                כִּי אִישׁ בְּנַחֲלָתוֹ יִדְבְּקוּ
        2  kashifchah                 כַּשִּׁפְחָה כַּגְּבִרְתָּהּ
        2  veshifchah                 וְשִׁפְחָה כִּי תִירַשׁ גְּבִרְתָּהּ
        2  leʾachekha                 הֱוֵה גְבִיר לְאַחֶיךָ
        2  chatsi                     חֲצִי הַמַּלְכוּת
        1  cham                       חָם
        1  noch                       חֲנוֹךְ
        1  CHET                       חֵת
        1  CHAM                       חָם
        1  chalatsav                  כָל גֶּבֶר יָדָיו עַל חֲלָצָיו כַּיּוֹלֵדָה
        1  hamizbeach                 הַמִּזְבֵּחַ עֵץ שָׁלוֹשׁ אַמּוֹת גָּבֹהַּ
        1  Chozeh                     חֹזֶה
        1  CHOUL                      חוּל
        1  CHEN                       חֵן
        1  leʾachi                    וַתִּסֹּב הַמְּלוּכָה וַתְּהִי לְאָחִי
        1  velaqachti                 וְלָקַחְתִּי הַמְּלוּכָה מִיַּד בְּנוֹ
        1  Laqach                     לָקַח

## 2 · À convertir aussi — résolues par leur composant

Des noms composés dont le `ch` appartient à un élément dont l'hébreu est connu.

**15 formes, 189 occurrences.**

       90  Chanokh-qui-marche-avec-Elohim           via Chanokh        חֲנוֹךְ
       39  Shem-fils-de-Noach                       via Noach          נֹחַ
       29  Lamekh-fils-de-Metoushelach              via Metoushelach   מְתוּשֶׁלַח
       17  Chanokh-fils-de-Qayin                    via Chanokh        חֲנוֹךְ
        2  ʾachuzat-ʿolam                           via ʾachuzat       אֲחֻזַּת עוֹלָם
        2  Chaqaq                                   via Chaqaq         חָקַק
        2  Yachid                                   via Yachid         יָחִיד
        1  Shalach                                  via Shalach        שָׁלַח
        1  Chalilah                                 via Chalilah       חָלִילָה לְּךָ
        1  Tachat                                   via Tachat         תַּחַת הָעֵץ
        1  Acharei                                  via Acharei        הֲגַם הֲלֹם רָאִיתִי אַחֲרֵי רֹאִי
        1  Chemar                                   via Chemar         חֵמָר
        1  la-CHAI                                  via CHAI           אֵם כָּל-חָי
        1  Na-CHOR                                  via CHOR           חֹר
        1  na-CHAM                                  via CHAM           חָם

## 3 · ⚠️ À NE JAMAIS TOUCHER — exclusions déclarées

==Déclarées, non oubliées.== Les deux parlent de la graphie au lieu de
l'employer :

    159  `ch`    le nom du digramme — « `ch` et `kh` ne sont pas deux
                 graphies du même son » (§2.9, §2.12, fiches)
     27  Bach    le mot allemand que le §2.12 cite pour expliquer le khaf

Les y convertir produirait des phrases qui ==disent le contraire de ce qu'elles
expliquent==.

## 4 · Fautes préexistantes — à corriger AVANT, dans un commit séparé

==Si la conversion passe d'abord, elles deviennent invisibles==, `ḥ` étant
désormais légitime. Trois d'entre elles se contredisent ==dans leur propre
ligne== : le niveau 3 écrit `ch` là où la glose voisine écrit `kh` ou nomme la
racine.

        4  beitecha                   כָּל-בֵּיתְךָ
        2  ʿarlatchem                 בְּשַׂר עָרְלַתְכֶם
        2  zarech                     זַרְעֵךְ
        2  lorech                     לֹטֵשׁ
        2  vayashochu                 וַיָּשֹׁכּוּ
        1  venichreta                 וְנִכְרְתָה הַנֶּפֶשׁ הַהִוא מֵעַמֶּיהָ
        1  hachemesh                  וַיְהִי הַשֶּׁמֶשׁ בָּאָה וַעֲלָטָה

**Ce que chacune devrait être :**

    beitecha      → beitekha      ךָ final, khaf sans dagesh
    ʿarlatchem    → ʿarlatkhem    כֶם, idem
    venichreta    → venikhreta    נִכְ, idem
    vayashochu    → vayashoku     כּוּ, kaf AVEC dagesh → k ; et la glose
                                  voisine écrit déjà *shakhakh* en kh
    zarech        → zarʿekh       le ayin n'est pas marqué (décision du 9 sept.)
    hachemesh     → hashemesh     le ch rend un shin
    lorech        → lotesh        ==deux lettres fausses== : un r pour le tet,
                                  un ch pour le shin. La glose de la même ligne
                                  nomme pourtant la racine *latash*.

## 5 · À lire — het présent, mais les comptes ne concordent pas

Le niveau 3 apparie plusieurs mots à la fois, donc l'alignement n'est pas sûr.
==Aucune ne se convertit sans lecture.==

        6  chayyim                    רוּחַ חַיִּים
        5  reach                      רֵיחַ הַנִּיחֹחַ
        4  ʾanachnu                   מַשְׁחִתִים אֲנַחְנוּ
        2  lapetach                   לַפֶּתַח חַטָּאת רֹבֵץ
        2  mashchitim                 מַשְׁחִתִים אֲנַחְנוּ
        2  hannichoach                רֵיחַ הַנִּיחֹחַ

## 6 · Résidu déclaré — aucune preuve trouvée

**157 formes, 275 occurrences.** C'est le reste
du travail, et il se fait ==à l'œil, une forme à la fois==.

==Pourquoi il n'est pas résolu par programme.== `sources/he-wlc/` porte les
lemmes, mais les apparier à une translittération demanderait de translittérer à
l'envers — c'est-à-dire ==la devinette que le §2.5 ter interdit==, dont le mode
d'échec n'est pas l'inertie mais ==la substitution silencieuse==.

Beaucoup sont manifestement des het — `nachash`, `ʾechad`, `chartumim`,
`machazeh`, `rachamim` — et ==« manifestement » n'est pas une preuve==. Deux
demandent une lecture d'un autre ordre : `Zucheus` et `Mich`, qui pourraient
n'être ni l'un ni l'autre.

       27  Chazon
        9  nachash
        9  Zucheus
        8  echad
        8  ʾacharekha
        7  chartumim
        5  shlichim
        4  Mich
        4  machazeh
        4  Machazeh
        4  chemlah
        4  vaharicho
        4  rachamim
        4  ʾacharei
        3  chataʾim
        3  tsalach
        3  revach
        3  reyach
        3  ROU-ach
        2  orchestr
        2  chanan
        2  lachai
        2  shefachot
        2  vayechi
        2  orchestra
        2  vayeshallach
        2  zavach
        2  hechel
        2  chayot
        2  revachah
        2  Malachie
        2  cha-NOKH
        2  CHE-sed
        2  ʾacharav
        2  e-CHAD
        2  Cha-NOKH
        2  ha-Shlichim
        2  nachamou
        2  choq
        2  chamishah
        1  machshavah
        1  chashav
        1  venechmad
        1  yoqach
        1  veʾeqchah
        1  acharav
        1  kachash
        1  chava
        1  chasar
        1  Charah
        1  Cheiq
        1  Barach
        1  nachal
        1  chata
        1  achat
        1  achadim
        1  psych
        1  char
        1  nochien
        1  tach
        1  technique
        1  chabala
        1  Enoch
        1  vayiqchu
        1  bechezva
        1  chanak
        1  tsamach
        1  ashchit
        1  loqchei
        1  shachar
        1  vayanichuhu
        1  lechayot
        1  chaser
        1  charav
        1  techilah
        1  achiv
        1  rou-ACH
        1  Echad
        1  Watchers
        1  ischyros
        1  chelle
        1  shlucho
        1  vayanach
        1  vayannichehu
        1  luchot
        1  chuqqat
        1  acheret
        1  venachah
        1  charismata
        1  ʾechat
        1  yiqach
        1  hechezik
        1  chazzeq
        1  chuqqot
        1  patach
        1  CHA-nokh
        1  ʾa-CHAR
        1  ʾa-cha-R
        1  Kas-lou-CHIM
        1  Te-RACH
        1  No-ACH
        1  cha-YAH
        1  Cho-VAH
        1  ACH
        1  a-ach
        1  ʾa-CHIV
        1  ʾa-CHI
        1  ʾa-CHIM
        1  Cho-ba-BISH
        1  miz-be-ACH
        1  CHA-lom
        1  cha-NA
        1  Beer-Lacha
        1  Zou-che-OUS
        1  nich-
        1  mechammato
        1  Ke-LACH
        1  cho-ZEH
        1  Chaldaioi
        1  Rou-ACH
        1  Ye-ri-CHO
        1  sha-li-ACH
        1  Me-tou-she-LACH
        1  Chid-de-QEL
        1  shif-CHAH
        1  She-mi-cha-ZAH
        1  chazon
        1  Cha-ma-TI
        1  Chi-VI
        1  Cho-RIM
        1  Chev-RON
        1  min-CHAH
        1  chat-TAT
        1  Me-chou-YA
        1  chan
        1  chouq-QAH
        1  She-LACH
        1  chokh-MAH
        1  Cha-RAN
        1  Yits-CHAQ
        1  cha-TA
        1  Cha-vi-LAH
        1  a-CH
        1  sha-CHAT
        1  hatashchit
        1  velechem
        1  Naf-tou-CHIM
        1  Ye-RACH
        1  Chit-TI
        1  cha-MESH
        1  chameshet
        1  Cha-tsar-ma-VET
        1  gui-CHON
        1  achever
        1  la-QACH
        1  Cha-VAH
        1  cho-SHEKH

---

*Matériau — à valider par l'auteur, et à exécuter après le pipeline.*
