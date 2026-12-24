# La forme latine de l'ONT en katakana

`kana.py` fait ce que ce document décrit. Chaque transcription est contrôlée : `encoder` relit son propre résultat, et refuse plutôt que de rendre un kana qui ne redonnerait pas la forme latine.

## 1. Le résultat

| épreuve | commande | score |
|---|---|---|
| titres des 3 898 fiches | `python3 kana.py eprouver` | 2 507 mots distincts sur 2 507 |
| liens et mots en gras du corps | idem | 2 622 sur 2 622 |
| les deux ensemble | idem | 2 808 sur 2 808, aucune collision |
| mots fabriqués, toutes les syllabes | `python3 kana.py syllabes` | 79 511 exacts, aucune collision, 14 refusés |

- L'épreuve compte des **mots**, minuscules comprises (la casse n'est pas portée). Traits d'union et espaces sont portés.
- `YHWH` est exclu exprès : voir le point 6.
- Les 14 refus sont des voyelles brèves suivies de *y* ou *w* (*suy*, *tow*…). Aucune forme des fiches n'en a.

## 2. L'idée, en quatre signes

Le kana reste celui qu'un Japonais lit déjà. Ce que le japonais ne distingue pas est porté par une marque légère. Qui ignore la marque lit quand même juste, à peu de chose près.

| signe | ce qu'il dit au lecteur | exemples |
|---|---|---|
| **petit kana** | la consonne seule, sans voyelle | ㇺ *m*, ㇱ *sh*, ㇳ *t* |
| **ʿ** devant un kana | ce son se fait au fond de la bouche ou de la gorge | ʿア *ʿa*, ʿハ *ḥa*, ʿカ *qa* |
| **゜** | un autre son que celui du kana nu | ラ゚ *la*, サ゚ *tha* (celui de *think*) |
| **˘** | voyelle très brève | ベ˘ *bə*, ア˘ *ʾă* |

Deux signes plus rares : **′** à la fin d'un mot qui n'est pas hébreu, **゠** à la fin d'une voyelle sans *-h* (9 formes en tout).

**Phrase d'emploi pour le lecteur** (à faire relire) : 「小さいカナは母音をつけずに読みます。ʿは喉の奥で、゜のついた字は舌先で（ラ゚は*l*、サ゚は*think*の*th*）、˘はごく短く。」

## 3. La table

### Consonnes

| latin | a | i | u | e | o | sans voyelle |
|---|---|---|---|---|---|---|
| ʾ | ア | イ | ウ | エ | オ | ʾ |
| ʿ | ʿア | ʿイ | ʿウ | ʿエ | ʿオ | ʿァ |
| h | ハ | ヒ | フ | ヘ | ホ | ㇵㇶㇹㇸㇹ (écho) |
| ḥ | ʿハ | ʿヒ | ʿフ | ʿヘ | ʿホ | ʿㇵ ʿㇶ ʿㇷ ʿㇸ ʿㇹ (écho) |
| kh | ッハ | ッヒ | ッフ | ッヘ | ッホ | ッㇵ ッㇶ ッㇷ ッㇸ ッㇹ (écho) |
| k | カ | キ | ク | ケ | コ | ㇰ |
| q | ʿカ | ʿキ | ʿク | ʿケ | ʿコ | ʿㇰ |
| g | ガ | ギ | グ | ゲ | ゴ | ㇰ゙ |
| s | サ | スィ | ス | セ | ソ | ㇲ |
| z | ザ | ズィ | ズ | ゼ | ゾ | ㇲ゙ |
| sh | シャ | シ | シュ | シェ | ショ | ㇱ |
| t | タ | ティ | トゥ | テ | ト | ㇳ |
| th | サ゚ | ス゚ィ | ス゚ | セ゚ | ソ゚ | ㇲ゚ |
| d | ダ | ディ | ドゥ | デ | ド | ㇳ゙ |
| ts | ツァ | ツィ | ツゥ | ツェ | ツォ | ツ |
| n | ナ | ニ | ヌ | ネ | ノ | ン |
| m | マ | ミ | ム | メ | モ | ㇺ |
| b | バ | ビ | ブ | ベ | ボ | ㇷ゙ |
| p | パ | ピ | プ | ペ | ポ | ㇷ゚ |
| v | ヴァ | ヴィ | ヴゥ | ヴェ | ヴォ | ヴ |
| f | ファ | フィ | フゥ | フェ | フォ | ㇷ |
| ř, et r dans un mot en ′ | ラ | リ | ル | レ | ロ | ㇽ |
| l | ラ゚ | リ゚ | ル゚ | レ゚ | ロ゚ | ㇽ゚ |
| y | ヤ | イィ | ユ | イェ | ヨ | ィ |
| w | ワ | ウィ | ウゥ | ウェ | ウォ | ゥ |

« Écho » : le petit kana reprend la voyelle qui précède (*mèlèkh* メレ゚ッㇸ, *řūaḥ* ルーァʿㇵ). Après une consonne ou en tête de mot : ㇷ, et ㇹ pour *h* simple, parce que ㇷ seul est déjà *f*.

Lettres rares, hors hébreu : *ch* チャ チ チュ チェ チョ ; *j* ジャ ジ ジュ ジェ ジョ ; *ḍ* ʿダ ; *x* ㇰㇲ (devant voyelle ㇰサ…).

### Voyelles

| latin | kana | exemple |
|---|---|---|
| a i u o, è | kana nu | *nèfèsh* ネフェㇱ |
| ā ī ū ō, é | kana + ー | *shém* シェーㇺ |
| ă ŏ | kana + ˘ | *ʾĂdonāy* ア˘ドナーィ |
| ə, et ĕ après ʾ ʿ ḥ h | rangée エ + ˘ | *bəřīth* ベ˘リーㇲ゚, *ʾĔlohīm* エ˘ロ゚ヒーㇺ |
| *a* furtif (*-ūaḥ*, *-ōaḥ*, *-éaʿ*) | petit ァ | *Noaḥ* ノァʿㇵ |

*ə* et *ĕ* partagent un seul signe sans se confondre : dans les fiches, *ĕ* ne vient qu'après une gutturale, *ə* jamais.

## 4. Les règles

1. **Consonne finale, ou devant une autre consonne** : petit kana. *Dāwid* ダーウィㇳ゙, *mishpāt* ミㇱパーㇳ. Trois n'ont pas de petit kana et prennent un grand signe libre : ン *n*, ヴ *v*, ツ *ts* (*vu* s'écrit ヴゥ et *tsu* ツゥ, donc rien ne se confond).
2. **Consonne doublée** : ッ. *mabbūl* マッブーㇽ゚, *Ḥawwāh* ʿハッワー. Pour *nn* et *mm*, on écrit ンナ et ㇺマ, comme en japonais.
3. **ッ devant ハ行 veut dire *kh***, comme dans バッハ. Ni *h* ni *ḥ* ne se doublent en hébreu : la place était libre. Un *f* doublé reste ッファ.
4. **ʾ devant voyelle ne s'écrit pas** : le ア japonais commence déjà ainsi. *ʾAvřāhām* アヴラーハーㇺ, *Mīkhāʾél* ミーッハーエーㇽ゚. Muet, il garde sa marque : *nāvīʾ* ナーヴィーʾ. Le lecteur n'y lit rien, et c'est juste.
5. **ʿ sans voyelle** : ʿァ, un reste de voix dans la gorge. *yādaʿ* ヤーダʿァ. Après un *a* furtif en fin de mot, la marque suffit : *Yéshūaʿ* イェーシューァʿ.
6. **-āh, -èh, -éh, -oh en fin de mot** : le *h* est muet, il ne s'écrit pas. *Sāřāh* サーラー, *Moshèh* モシェ. C'est l'absence de *h* qui se marque, par ゠ : *bəné* ベ˘ネー゠. Ailleurs, et après *a* bref (*nogah*), le *h* s'écrit.
7. **Mot qui n'est pas hébreu** : *r*, *e* nu, *ē*, *x*, *ch*, *j*, ou une voyelle sans consonne devant. Il prend ′ à la fin, et le kana s'y lit simplement : ア est *a* (non *ʾa*), エ est *e*, エー est *ē*, ラ est *r*, ウー est *ou* (le ου grec, un seul son). *Loukas* ル゚ーカㇲ′. 221 mots sur 2 808.
8. **Trait d'union** ＝, **espace** ・. *Bèn-ḥèsèd* ベン＝ʿヘセㇳ゙.
9. **Groupes en tête de mot** : petits kana à la suite. *Priskilla* ㇷ゚リㇲキッラ゚′.

## 5. Soixante-sept exemples

| latin | kana | latin | kana |
|---|---|---|---|
| ʾAvřāhām | アヴラーハーㇺ | ʾèřèts | エレツ |
| ʾAvřām | アヴラーㇺ | bəřīth | ベ˘リーㇲ゚ |
| Sāřāh | サーラー | řūaḥ | ルーァʿㇵ |
| Yitsḥāq | イィツʿハーʿㇰ | nèfèsh | ネフェㇱ |
| Yaʿăqov | ヤʿア˘ʿコヴ | nəshāmāh | ネ˘シャーマー |
| Yisřāʾél | イィㇲラーエーㇽ゚ | ḥokhmāh | ʿホッㇹマー |
| Moshèh | モシェ | ḥèsèd | ʿヘセㇳ゙ |
| Miřyām | ミㇽヤーㇺ | ʾĕmūnāh | エ˘ムーナー |
| Dāwid | ダーウィㇳ゙ | tsèdèq | ツェデʿㇰ |
| Shəlomoh | シェ˘ロ゚モ | tsədāqāh | ツェ˘ダーʿカー |
| Shəmūʾél | シェ˘ムーエーㇽ゚ | mishpāt | ミㇱパーㇳ |
| Yiřməyāhū | イィㇽメ˘ヤーフー | shālōm | シャーロ゚ーㇺ |
| Yəḥèzqéʾl | イェ˘ʿヘㇲ゙ʿケーʾㇽ゚ | ʿōlām | ʿオーラ゚ーㇺ |
| Dāniyyéʾl | ダーニッイェーʾㇽ゚ | qodèsh | ʿコデㇱ |
| Yəshaʿyāhū | イェ˘シャʿァヤーフー | kāvōd | カーヴォーㇳ゙ |
| Mīkhāʾél | ミーッハーエーㇽ゚ | tōřāh | トーラー |
| Malʾākhī | マㇽ゚アーッヒー | mèlèkh | メレ゚ッㇸ |
| Zəkhařyāhū | ゼ˘ッハㇽヤーフー | malʾākh | マㇽ゚アーッㇵ |
| Nəvūkhadnètstsař | ネ˘ヴゥーッハㇳ゙ネッツァㇽ | nāvīʾ | ナーヴィーʾ |
| Bélətshaʾttsař | ベーレ゚˘ㇳシャʾㇳツァㇽ | kohén | コヘーン |
| Ḥawwāh | ʿハッワー | kəřūv | ケ˘ルーヴ |
| Noaḥ | ノァʿㇵ | ʾishshāh | イッシャー |
| Qayin | ʿカイィン | dāvāř | ダーヴァーㇽ |
| Hèvèl | ヘヴェㇽ゚ | tōv | トーヴ |
| Lèmèkh | レ゚メッㇸ | lév | レ゚ーヴ |
| Ḥannāh | ʿハンナー | mabbūl | マッブーㇽ゚ |
| Řāḥél | ラーʿヘーㇽ゚ | Paulos | パウロ゚ㇲ′ |
| Yəhōshuaʿ | イェ˘ホーシュァʿ | Loukas | ル゚ーカㇲ′ |
| Yéshūaʿ | イェーシューァʿ | Alexandros | アレ゚ㇰサンㇳ゙ロㇲ′ |
| ʾĔlohīm | エ˘ロ゚ヒーㇺ | Timotheos | ティモセ゚オㇲ′ |
| ʾÉl | エーㇽ゚ | Korinthos | コリンソ゚ㇲ′ |
| ʾĂdonāy | ア˘ドナーィ | Efesos | エフェソㇲ′ |
| ʾĀdām | アーダーㇺ | Khloē | ッㇷロ゚エー′ |
| ʾădāmāh | ア˘ダーマー |  |  |

`planche.png`, à côté de ce fichier, montre les cas difficiles en Hiragino Sans, Hiragino Mincho et Noto Sans CJK, sur fond sombre.

## 6. YHWH

**Aucune transcription.** Quatre lettres, et rien d'autre dans le texte : un kana obligerait à choisir des voyelles, donc à prononcer. `encoder("YHWH")` lève une erreur exprès. À côté de `YHWH`, on ne met rien, ni parenthèse vide, ni 「ヤハウェ」, ni 「主」.

## 7. Les choix, et ce qui a été écarté

| question | retenu | écarté, et pourquoi |
|---|---|---|
| *l* et *ř* | ラ゚ et ラ | Marquer *ř* : il fallait inventer un signe, et ラ est plus près de *ř*. Mettre l'un des deux en hiragana (procédé attesté) : le nom est suivi d'une particule en hiragana, l'œil ne verrait plus où il finit. |
| *th* | サ゚ | タ゚ : aucun précédent trouvé. タ nu : c'est *t*, et le son n'y est pas. |
| *ḥ*, *q*, *ʿ* | une seule marque ʿ | Trois signes à apprendre au lieu d'un. カ゚ pour *q* : ce signe vaut déjà *ŋ* (鼻濁音). |
| *kh* | ッハ | ㇰハ : plus près des formes connues (アビメレク), mais on y lit « ku-ha ». La fiche décrit le *ch* de *Bach*, et バッハ est l'exemple même du tableau officiel. |
| *ʾ* devant voyelle | rien | ʾア partout : environ quatre noms sur dix chargés d'une marque que l'oreille ne demande pas. |
| voyelle initiale grecque | ′ en fin de mot | ’ア : c'est l'usage okinawaïen, mais ’ ressemble trop au ʾ latin, qui dit l'inverse. |
| *g d b z* finals | ㇳ゙ | ド : c'est *do*, et ドゥ est *du*. |
| *hu* et *fu* | フ et フゥ | ホゥ pour *hu* : ヤーホゥー au lieu de ヤーフー. |
| *l*, *ř* finals en écho (ㇻㇼㇽㇾㇿ) | ㇽ toujours | L'aïnou fait les deux. Un seul signe se retient mieux, et les Japonais finissent déjà ces mots en ル. |

**L'arbitrage principal.** Lisibilité et réversibilité se heurtent surtout sur *l*, *th*, *ə* et *ḥ*. Le kana y reste celui que le lecteur attend (ラ, ハ, エ段), sauf pour *th*, où le son l'a emporté : 「ベリーㇲ」 plutôt que le 「ベリート」 de l'usage. C'est le choix le plus discutable ; voir les doutes.

## 8. Les précédents, lus

| ce qu'il fonde | source |
|---|---|
| ヴァ, ティ, トゥ, ツィ, ウィ, イェ ; バッハ avec ッ ; ー pour les longues ; マルコ＝ポーロ | 外来語の表記, 内閣告示, 1991 : [cas du second tableau](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gairai/honbun05.html), [ン ッ ー et tirets](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gairai/honbun06.html) |
| petits kana pour une consonne sans voyelle (サㇰ *sak*, ロㇿ *ror*, ㇷ゚, ㇵㇶㇷㇸㇹ pour le *h* final de Sakhaline) ; ㇽ à la place de l'écho | [Wikibooks, アイヌ語 文字と発音](https://ja.wikibooks.org/wiki/%E3%82%A2%E3%82%A4%E3%83%8C%E8%AA%9E_%E6%96%87%E5%AD%97%E3%81%A8%E7%99%BA%E9%9F%B3) |
| **サ゚ = [θa]** (国頭語) ; signe de gorge devant le kana (ʔワ) ; ア nu = [ʔa] ; フゥ = [fu], スィ, ツゥ, イィ = [ji], ウゥ = [wu] ; ヴ et petits kana pour la consonne seule ; リ゚ = [l] | Préfecture d'Okinawa, [沖縄県における「しまくとぅば」の表記について](https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/009/625/02_shimakutubahyouki.pdf), 2022 |
| ラ゚リ゚ル゚レ゚ロ゚ pour *l*, contre ラ pour *r*, à l'ère Meiji ; カ゚ = [ŋ] | [Wikipédia, 半濁点](https://ja.wikipedia.org/wiki/%E5%8D%8A%E6%BF%81%E7%82%B9) (l'article ne donne pas de source pour Meiji) |
| フー = *hu* et フゥー = *fu* ; petit kana ハ行 conseillé pour *h* en fin de syllabe ; アィ = *ay* ; ・ et ＝ ; mais ع et ء confondus, écrits ア | [現代ペルシア語のカナ表記表](https://www.ioc.u-tokyo.ac.jp/~5jimu/books/PDF/persian_kana.pdf), d'après 上岡弘二・吉枝聡子 |
| [x] allemand rendu par la rangée ハ, en écho de la voyelle (は, ほ, ふ) ; hiragana pour distinguer *r* de *l* | [Takahashi, Hokkaidō](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/54069/010_TAKAHASHI.pdf), étude sur les dictionnaires allemand-japonais |
| ʿ final arabe rendu par ア (ハムザトル・カタア pour *qaṭʻi*) | [Kosugi, KIAS, Kyoto](https://kias.asafas.kyoto-u.ac.jp/1st_period/contents/pdf/kb2_2/09kosugi.pdf), terminologie des manuels d'arabe |

**Ce que je n'ai pas trouvé.**

- Aucun système en kana, réversible ou non, pour l'hébreu. Le système est donc un assemblage, non une norme.
- Aucun usage de ʿ devant ハ ou カ. Le procédé (une marque de gorge devant le kana) est attesté à Okinawa avec ʔ ; l'étendre à *ḥ* et *q* est de moi.
- Aucun usage de ˘ après un kana. Le signe vient de la phonétique, l'emploi est de moi. De même ′ et ゠.
- Les règles de l'*Iwanami Islam Jiten*, que la revue de Kyoto prend pour modèle ([投稿規定](https://kias.asafas.kyoto-u.ac.jp/kyodo/pdf/kb5_1and2/29kitei.pdf)) : je ne les ai pas lues. Les pages de règles de Wikipédia pour l'arabe et l'hébreu n'existent pas aux adresses essayées.
- Les signes propres à l'Église orthodoxe, cités par `portes.md` : recherche faite, aucune page lue.

## 9. L'affichage

- **macOS** : les trois Hiragino testées (角ゴシック, 明朝, 丸ゴ) ont tous les signes, sauf ʾ et ʿ, que le système prend dans une autre police. Rendu vérifié à l'image dans WebKit : rien ne se chevauche. iOS n'a pas été essayé sur un appareil.
- **Android** : Noto Sans CJK JP n'a pas ʾ, ʿ ni ˘, pris eux aussi ailleurs. Le rond de ラ゚ et de サ゚ y touche la barre du haut. Cela reste lisible à 17 px, mais c'est moins net que dans Hiragino. Testé ici dans WebKit avec la police, non sur un appareil Android.
- **Unicode** : ラ゚, サ゚, ㇽ゚, ㇳ゙ sont deux caractères (kana + U+309A ou U+3099). Employer les signes combinants, jamais ゜ ou ゛ isolés, qui prennent une case entière. Comparer après normalisation NFC, comme le fait le programme.
- **Écriture verticale** : non testée.

## 10. Les limites

- **L'accent tonique n'est pas porté.** La forme latine ne le porte pas non plus ; la rubrique 発音 le donne.
- **La casse est perdue** : *Shém* et *shém* ont le même kana.
- **Le kana suit la forme latine, erreurs comprises.** *Shalem*, *Ashdōd*, *Bařaqel*, *Danʾel* ne sont pas écrits selon le système de l'ONT, et prennent donc ′ comme des mots étrangers. *Syrie* et *Joavon* sont des formes d'emprunt.
- **Le découpage de *tsh*** est ambigu en latin : *ts+h* dans *Yitshāř*, *t+sh* dans *Bélətshaʾttsař*. Le programme lit *ts+h*, avec une exception pour le second.
- **Une recherche au clavier** (アブラハム, エルサレム) ne trouvera pas ces kana. Il faudra une clé de recherche repliée, à part ; je ne l'ai pas faite.
- **VoiceOver** : je n'ai pas vérifié comment il lit les petits kana ni les marques.
- **`guide.md`** donne aujourd'hui une autre lecture, simplifiée, pour les titres (イツハク, *th* = タ行, sans ー). Si ce système est retenu, il faudra changer cette règle, sinon deux kana coexisteront.

## 11. Doutes : ce qu'un locuteur doit dire

1. **サ゚ pour *th*.** Le lecteur entend-il *think*, ou lit-il « sa » ? ベ˘リーㇲ゚ le gêne-t-il s'il connaît ルツ ou ナタン ?
2. **ʿ devant ハ et カ.** La marque est-elle vue comme une consigne, ou comme une apostrophe tombée là ? Yaʿăqov, ヤʿア˘ʿコヴ, est-il trop chargé ?
3. **ッハ pour *kh*.** ミーッハーエーㇽ゚ se lit-il sans pause gênante ? En tête de mot (ッㇷロ゚エー′, *Khloē*), ce début étonne-t-il ?
4. **˘.** Est-il compris sans explication, ou lu comme une décoration ? C'est la marque la plus fréquente.
5. **Les petits kana voisés**, ㇳ゙ ㇰ゙ ㇷ゙ ㇲ゙ : je n'ai pas trouvé de précédent. Sont-ils lisibles pour un œil fatigué ?
6. **イィ pour *yi*** : イィツʿハーʿㇰ est-il lu « i-i-tsu » ?
7. **ʿァ** : lu comme une voyelle en trop, ou comme un son de gorge ?
8. **La phrase d'emploi** du point 2 : est-elle claire, et naturelle ?
9. **Pour l'auteur, non pour le locuteur** : faut-il mettre ce kana à chaque occurrence, ou une fois, sous le titre de la fiche ? Il est dense ; je conseille le titre seul.

---

**Éprouver.** `python3 kana.py eprouver <fiches nues>` : les fiches de `traductions/` portent déjà les transcriptions, donc l'épreuve se lance sur des fiches qui n'en ont pas encore.
