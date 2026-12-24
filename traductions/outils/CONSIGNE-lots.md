# Traduire un lot

Dossier de travail : /private/tmp/claude-501/s/853271753156/scratchpad (toujours `cd` dedans). `<L>` est le code de la langue.

1. Lis en entier `tr/CONSIGNE.md`, puis `tr/<L>/guide.md`. Lis deux fiches déjà faites, pour le ton : `tr/<L>/bati/Hagar.md` et `tr/<L>/bati/Gidʿon.md`.
2. Traduis `tr/lots/lot-NNN.txt` dans `tr/<L>/lot-NNN.txt`. Les lignes `@@@ fiche : …` disent de quelle fiche viennent les phrases suivantes : ne les recopie pas, mais sers-t'en (homme ou femme, sujet). En cas de doute, ouvre la fiche française `fiches/lexique/<nom>.md`.
3. Écris par paquets d'une soixantaine de phrases, à la suite dans le même fichier. Traduis toi-même, phrase par phrase, en pensant à ce qu'elle veut dire : pas de script qui remplace des mots, pas de service de traduction, pas de sous-agent.
4. Contrôle : `python3 traduire.py verifier <L> tr/<L>/lot-NNN.txt`, jusqu'à « 0 erreur(s) ».
5. Relis trente phrases au hasard de chaque lot, à côté du français. Cherche surtout : un sens inversé, une nuance perdue (« peut-être », « semble »), his/her faux, un mot français oublié.

Ne touche qu'à tes fichiers `tr/<L>/lot-NNN.txt`. D'autres traducteurs travaillent à côté.

## Ce que l'anglais a appris

- Jamais de « : » ni de chiffre collé juste après un renvoi (`*2 Samuel* 7 :`) : le script ne le reconnaît plus. Mets un tiret ou une virgule.
- « son, sa » ne dit pas si la personne est un homme ou une femme : regarde le sujet de la fiche.
- Une phrase qui parle du français, ou des Bibles françaises, doit devenir vraie pour ton lecteur. « Paris » pris en exemple : prends une ville de sa langue si l'exemple ne marche plus.
- Quand le français cite un verset, traduis le français, pas une Bible que tu connais.
- Le nombre de `*`, `==`, `**` reste le même, phrase par phrase.
- Quand le verificateur refuse une phrase, relis-la : ne déplace pas une marque au hasard pour le faire taire.

Réponse finale, en 10 lignes au plus : lots finis ou non, erreurs de sens du français (clé + ce qui cloche ; pas les simples graphies de noms), choix qui manquent au guide. Pas de résumé de la méthode.
