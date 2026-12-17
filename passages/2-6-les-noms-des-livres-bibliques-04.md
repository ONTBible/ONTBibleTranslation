# 2.6 Les noms des livres bibliques

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.6 Les noms des livres bibliques », partie 4. Empreinte de la section : `c6ecf83d849d125b`. Régénérer : `python3 knowledge/decouper.py`.*

**Répertoire des noms — Igerot (Lettres) :**
| Nom français | Translittération ONT | Hébreu | Notes |
|---|---|---|---|
| Romains | *El ha-Romiyim* | אֶל הָרוֹמִיִּים | Igerot de Shaul |
| 1 Corinthiens | *ʾEl ha-Qorintiyyim Alef* | אֶל הַקּוֹרִינְתִּיִּים א׳ | Igerot de Shaul |
| 2 Corinthiens | *ʾEl ha-Qorintiyyim Bet* | אֶל הַקּוֹרִינְתִּיִּים ב׳ | Igerot de Shaul |
| Galates | *El ha-Galatiyim* | אֶל הַגָּלָטִיִּים | Igerot de Shaul |
| Éphésiens | *El ha-Efesiyim* | אֶל הָאֶפֶסִיִּים | Igerot de Shaul |
| Philippiens | *El ha-Filipiyim* | אֶל הַפִּילִיפִּיִּים | Igerot de Shaul |
| Colossiens | *El ha-Qolossiyim* | אֶל הַקּוֹלוֹסִּיִּים | Igerot de Shaul |
| 1 Thessaloniciens | *ʾEl ha-Tessaloniqiyyim Alef* | אֶל הַתֶּסָּלוֹנִיקִיִּים א׳ | Igerot de Shaul |
| 2 Thessaloniciens | *ʾEl ha-Tessaloniqiyyim Bet* | אֶל הַתֶּסָּלוֹנִיקִיִּים ב׳ | Igerot de Shaul |
| 1 Timothée | *ʾEl Timotiyyos Alef* | אֶל טִימוֹתִיּוֹס א׳ | Igerot de Shaul |
| 2 Timothée | *ʾEl Timotiyyos Bet* | אֶל טִימוֹתִיּוֹס ב׳ | Igerot de Shaul |
| Tite | *El Titos* | אֶל טִיטוֹס | Igerot de Shaul |
| Philémon | *El Filemon* | אֶל פִּילֵמוֹן | Igerot de Shaul |
| Hébreux | *Igeret ha-Ivrim* | אִגֶּרֶת הָעִבְרִים | Anonyme — ancrée dans *Vayiqra* |
| Jacques | *Igeret Yaʿaqov* | אִגֶּרֶת יַעֲקֹב | *Yaʿaqov* (יַעֲקֹב) — "talon / il supplante" |
| 1 Pierre | *ʾIggeret Kefaʾ Alef* | אִגֶּרֶת כֵּיפָא א׳ | *Kefaʾ* (כֵּיפָא) — araméen : "roc" |
| 2 Pierre | *ʾIggeret Kefaʾ Bet* | אִגֶּרֶת כֵּיפָא ב׳ | |
| 1 Jean | *ʾIggeret Yoḥanan Alef* | אִגֶּרֶת יוֹחָנָן א׳ | *Yoḥanan* (יוֹחָנָן) |
| 2 Jean | *ʾIggeret Yoḥanan Bet* | אִגֶּרֶת יוֹחָנָן ב׳ | |
| 3 Jean | *ʾIggeret Yoḥanan Gimel* | אִגֶּרֶת יוֹחָנָן ג׳ | |
| Jude | *Igeret Yehudah* | אִגֶּרֶת יְהוּדָה | *Yehudah* (יְהוּדָה) — "celui qui est loué" |

**Une ligne par livre, même quand ils portent le même nom — 17 décembre 2026.**
Les cinq livres doubles ou triples (*Corinthiens*, *Thessaloniciens*, *Timothée*,
*Pierre*, *Jean*) tenaient chacun sur une ligne, « 1-2 Corinthiens ». Le pipeline
lit cette table pour reconnaître un renvoi, et il ==refuse de déduire== « 2
Corinthiens » de « 1-2 Corinthiens » : ce serait juger sur une forme que le vault
n'écrit pas. Aucun renvoi vers ces onze livres n'était donc touchable, nulle part.
Chaque livre a maintenant sa ligne, avec le rang que `corpus-order.md` lui donne
(*Alef*, *Bet*, *Gimel*). Relevé par la session iOS sur une fiche que Gloire
montrait, où seule « Jérémie 1:8 » s'ouvrait.
