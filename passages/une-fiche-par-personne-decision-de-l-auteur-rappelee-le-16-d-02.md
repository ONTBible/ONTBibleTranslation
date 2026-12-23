# Une fiche par personne — décision de l'auteur, rappelée le 16 décembre 2026

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « Une fiche par personne — décision de l'auteur, rappelée le 16 décembre 2026 », partie 2. Empreinte de la section : `9f7d02427d236d15`. Régénérer : `python3 knowledge/decouper.py`.*

- ==Chaque personne de la Bible a sa fiche, sans exception==, décision de
  l'auteur du 23 décembre 2026 : *« je veux une fiche pour chaque personne, sans
  exception »*. Elle remplace la règle qui n'en donnait qu'aux noms touchés par
  un lien. Même celui dont le texte ne dit que le nom en a une, courte, qui dit
  ce que le texte donne et où il se tait.
- ==Une personne que le texte montre sans la nommer a sa fiche== — la femme de
  Lōt, la Samaritaine. Son titre dit qui elle est, sa Source s'écrit
  `— · *(le texte ne donne pas son nom)*`, et elle n'a pas de rubrique
  Prononciation. Un nom qu'un texte plus tardif lui donne se cite avec sa source.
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
