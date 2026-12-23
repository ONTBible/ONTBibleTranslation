# 2.6 Les noms des livres bibliques

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.6 Les noms des livres bibliques », partie 4. Empreinte de la section : `59b82d49be42e901`. Régénérer : `python3 knowledge/decouper.py`.*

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
