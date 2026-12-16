# 11 décembre 2026, la nuit — Android : sur téléphone, Qahal devient un panneau découvert

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, la nuit — Android : sur téléphone, Qahal devient un panneau découvert », partie 2. Empreinte de la section : `62f76e921c6ef6c2`. Régénérer : `python3 knowledge/decouper.py`.*

**Un défaut trouvé à l'écran et corrigé** : le ressort dépasse sa cible au
retour, `avancement` passe un instant sous 0, et un rayon de coin négatif
faisait planter Compose au premier toucher qui refermait la carte. La forme,
l'ombre et le voile lisent désormais une valeur bornée ; la position garde
son rebond.

**Sans objet sur Android** :
- la carte du verset du jour n'ouvre pas de passage (l'écran Qahal d'Android
  n'a que « Partager ») ;
- Android n'a pas de lien `ont://onglet/…` ni d'argument d'onglet initial.

Mesuré sur `ONT-Pixel9`, en sombre :
- en français :
  - ☰, panneau, feuille du compte, fondu sous « réduire les animations » ;
  - un glissement **lent** au milieu de l'écran ouvre, un glissement lent en
    sens inverse referme (par la distance, pas par la vitesse) ;
  - le défilement vertical est intact, et en lecture le geste reste celui
    de la liseuse ;
- en hébreu : le panneau à droite, la carte vers la gauche ;
- aucun plantage relevé.

Aucun texte neuf : « Fermer » vient de la clé d'iOS.

**Spécification finale** (iOS #608, validée par Gloire sur iPhone), reprise
ici dans la même PR :
