# 11 décembre 2026, la nuit — Android : sur téléphone, Qahal devient un panneau découvert

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, la nuit — Android : sur téléphone, Qahal devient un panneau découvert », partie 3. Empreinte de la section : `62f76e921c6ef6c2`. Régénérer : `python3 knowledge/decouper.py`.*

- **Le panneau recule, il ne coulisse plus** : échelle 0,90 couvert → 1
  découvert, sous une ombre noire de 70 % qui se lève.
- **La carte rangée** :
  - largeur min(90 %, 430 dp) ;
  - voile noir de 60 % × l'avancement, coins de 40 dp × l'avancement, ombre ;
  - un liseré de lumière : dégradé blanc de 38 % en haut à 6 % en bas, 1 dp,
    à l'opacité de l'avancement.
- **Sans objet sur Android** : l'entrée animée du contenu de Qahal (Android
  n'en a pas, le panneau paraît dès le premier point du geste) et la barre de
  défilement (Compose n'en dessine pas).
- **La recherche est un onglet** (`Onglet.RECHERCHE`, dans la barre et dans le
  rail). Son champ prend le focus à l'arrivée. L'écran poussé `Ecran.Recherche`
  et la loupe de la Bible disparaissent ; un état enregistré « recherche »
  retombe sur les onglets.
- **Le champ en tête de la Bible filtre** :
  - les livres, à plat, sans l'arbre des modes, par nom ONT, nom français ou
    nom reçu ;
  - accents et casse ignorés (`SearchEngine.fold`) ;
  - **la requête est celle de l'onglet Recherche** (`SearchModel.requete`).
  Rien ne répond : « Aucun résultat pour « … » » et la ligne d'Apple,
  formulations exactes de `ContentUnavailableView.search` relevées par wE:p4
  dans SwiftUI.framework, tutoiement allemand et espagnol d'Apple compris,
  pour la parité exacte avec iOS. Android n'a pas d'onglet Chuqqot : il n'y a
  pas de second filtre.
- **Le clavier se range** (`ClavierQuiSeRange`, à la racine) :
  - au glissement vers le bas sur une liste, par une connexion de défilement
    imbriqué ;
  - au toucher hors de tout champ déclaré (`zoneDeSaisie`), observé sans être
    consommé : le bouton visé reçoit quand même son toucher.

Mesuré sur `ONT-Pixel9`, en sombre :
- l'onglet Recherche ouvre le clavier sur son champ ;
- « gen » dans la Bible donne Genèse seule, et « zzqx » l'écran « aucun
  résultat » ;
- la requête se retrouve d'un onglet à l'autre ;
- un glissement vers le bas range le clavier, un toucher à côté aussi ;
- clavier ouvert, toucher « Genèse » range le clavier **et** ouvre le livre ;
- aucun plantage relevé.

**Pour le site** : rien.
