# 11 décembre 2026, la nuit — Android : sur téléphone, Qahal devient un panneau découvert

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, la nuit — Android : sur téléphone, Qahal devient un panneau découvert », partie 1. Empreinte de la section : `62f76e921c6ef6c2`. Régénérer : `python3 knowledge/decouper.py`.*

Pendant Android du commit iOS 43836d5 (branche `qahal-dans-un-panneau`).
Décision de Gloire, vers 3 h, devant les apps Claude et ChatGPT, relayée par
iOS, qui tient le dossier.

**En largeur compacte seulement** (la largeur de fenêtre, la même mesure que
`NavigationSuiteScaffold`) :
- la barre ne garde que Bible et Lexique (Android n'a pas d'onglet Chuqqot) ;
- un ☰ en tête de la barre, à la racine de chaque onglet, a pour nom « Qahal »
  au lecteur d'écran ;
- `PanneauDecouvert` :
  - la vue principale, barre comprise, glisse comme une carte (coins
    arrondis, ombre, voile) ;
  - le panneau, dessous, suit à 1/5 de la vitesse ;
  - largeur min(84 %, 380 dp), ressort léger, fondu seul sous « réduire les
    animations » ;
  - retourné en droite-à-gauche ;
  - toucher ou glisser la carte la referme, le retour du système aussi ;
  - un passage ou un réglage ouvert le referme ;
- le panneau contient `QahalTab` tel quel, et en bas un bouton rond en verre
  qui ouvre la **feuille du compte**, pleine. Le bouton montre la silhouette :
  Android ne reçoit ni portrait ni nom ;
- un onglet Qahal ou Compte restauré (état enregistré, tablette repliée)
  ouvre le panneau ou la feuille, et l'onglet de barre d'avant reste
  sélectionné ;
- l'écran du compte est écrit une fois (`ecranDuCompte`), pour l'onglet de
  tablette et pour la feuille. Depuis la feuille, un réglage se pousse en
  plein écran, comme depuis l'onglet.

**Largeur régulière (tablette)** : rien ne change.

**Le geste, revu par Gloire au premier essai sur iPhone** : le panneau
s'ouvre en glissant vers l'ouverture **n'importe où** sur l'écran, comme dans
Claude. Le geste ne démarre que sur un mouvement nettement horizontal
(|dx| > 1,5 × |dy|), et seulement à la racine. Il passe après les enfants
(passe `Main`) : une liste ou un carrousel qui consomme le mouvement
l'emporte.

Ça règle aussi l'écart du bord qu'Android imposait (la navigation par gestes
y met le retour du système) : plus de `systemGestureExclusion`, le bord reste
au système.

**La fermeture se mesure à l'écran**, et non dans la carte qui suit le doigt :
dans ses propres coordonnées, le doigt ne bougeait presque pas, et la carte
ne se refermait jamais. C'était le défaut d'iOS, repris ici avant qu'il
n'arrive.
