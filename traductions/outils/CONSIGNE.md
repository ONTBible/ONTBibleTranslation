# Traduire les fiches de noms et de mots de l'ONT

L'ONT est une traduction française des textes hébraïques. Un lecteur touche un nom ou un mot et lit une fiche. Gloire Bikouta, l'auteur, veut ces fiches dans la langue du lecteur.

## Les fichiers (dossier `tr/`)

- `tr/gabarits.txt` : les phrases répétées. `⟦1⟧`, `⟦2⟧`… tiennent la place d'un nom, d'un nombre, d'un renvoi. À rendre dans `tr/<langue>/gabarits.txt`.
- `tr/lots/lot-<n>.txt` : les phrases des fiches. À rendre dans `tr/<langue>/lot-<n>.txt`.
- Format, à l'entrée comme à la sortie : `@@ clé`, puis la phrase sur UNE ligne. Mêmes clés, même ordre, aucune sautée.
- `tr/<langue>/guide.md` : les choix de la langue. À lire s'il existe, à suivre sans le changer.

## Ce qui ne se traduit pas : à recopier signe pour signe

- `[[clé|nom]]` et `[[clé]]`. Si ce qui suit `|` est du français courant (« le roi »), traduis seulement cette partie.
- `**mot**` : les mots hébreux laissés en hébreu (**naviʾ**, **ḥèsèd**). Jamais traduits, jamais remplacés par « prophète » ou « grâce ».
- Les translittérations avec leurs signes : *gādaʿ*, ʾAvřāhām, Yəřūshālayim. Les noms de personnes et de lieux gardent la graphie de la fiche : jamais Abraham, Jerusalem, モーセ, 摩西.
- L'écriture hébraïque et grecque, les adresses web, les titres d'ouvrages.
- Les renvois : `*Genèse* 32:29 (32:28)` reste EN FRANÇAIS, tel quel. Un script met le nom du livre dans la langue. Laisse-les à une place où un nom de livre va bien.
- Les marques `==…==`, `*…*`, `**…**`, `##`, `#`, `-`, `>` : même nombre. Dans `# Nom, fils de Nom`, traduis le descripteur, pas les noms.

## Comment traduire

- Une langue simple et directe, celle d'un bon guide qui parle à quelqu'un qui n'y connaît rien. Phrases courtes. Pas de mot savant là où le français n'en a pas.
- Le sens exact : ne rien ajouter, ne rien adoucir, ne pas harmoniser avec une Bible que tu connais. Un « peut-être » reste un peut-être. Les versets cités se traduisent depuis le français de la fiche.
- « l'ONT » reste ONT. « le témoin » veut dire le texte hébreu ancien. « le shém » est le nom, avec tout ce qu'il porte.
- Une phrase qui explique le français (« comme dans « loup » », « le *r* français », « ce que le français perd ») doit être vraie pour TON lecteur : prends un exemple de sa langue qui donne le même son ; s'il n'y en a pas, décris le geste. Jamais un exemple faux.
- Les guillemets et la ponctuation de la langue cible.
- Aucune catégorie chrétienne ou grecque ajoutée : « péché », « ange », « prophète », « Saint-Esprit », « âme » n'entrent que si le français de la fiche les écrit.

## Contrôler

`python3 traduire.py verifier <langue> tr/<langue>/<fichier>` depuis le dossier de travail, jusqu'à « 0 erreur(s) ». Puis relis vingt phrases au hasard, à côté du français.
Une erreur dans le français de la fiche : ne la corrige pas, signale-la dans ta réponse avec sa clé.
