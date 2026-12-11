# 11 décembre 2026, midi — l'atelier est servi depuis S3, et pousser n'est plus publier

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, midi — l'atelier est servi depuis S3, et pousser n'est plus publier », partie 2. Empreinte de la section : `3e545c9a3ddab45e`. Régénérer : `python3 knowledge/decouper.py`.*

**Deux identités pour une même infrastructure.** Terraform employait le profil
`ont`, que `backend/terraform/main.tf` pose comme l'identité du projet ; les
scripts appelaient `aws` avec le profil par défaut du poste. Rien ne le montrait
tant qu'ils ne lisaient que la Lambda. Le bucket l'a rendu visible, et de la
pire façon : ==le déploiement refusait en annonçant un atelier amputé, là où il
n'y avait qu'un accès refusé==. La session iOS l'a dit en une ligne : *« un
message trompeur sur une garde, c'est une garde qu'on finit par contourner »*.
#612 aligne les scripts sur Terraform — jamais par-dessus un `AWS_PROFILE` déjà
posé, rien en CI —, et le refus nomme désormais son code.

**Une réussite qui ne dit pas d'où elle vient ne prouve rien.** Le zip de repli
portait les mêmes octets que S3 : une réponse réussie ne disait pas sa source,
et un objet introuvable retombe sur le zip sans une ligne de journal. Le journal
de la Lambda, lui, n'écrivait que les échecs — zéro erreur sur quarante
invocations ne disait donc rien de plus. On a republié l'essai sous une
estampille neuve, que seul S3 avait ; l'app ne l'a pas annoncée, et rien ne
permettait de savoir pourquoi. Les durées s'accordaient avec une relecture —
315 ms sur un environnement chaud, 751 ms sur un neuf —, ==mais une durée n'est
pas une source==. #614 rend la preuve permanente : chaque revalidation écrit sa
source, son ETag et son estampille. La première ligne est arrivée à 12:30:23Z, une seconde après une relance de l'app de l'auteur : ==« atelier : relu dans S3 »==, sur la clé de l'essai, avec l'estampille 12:04:13Z et l'ETag de l'objet servi. La ligne dit sa source elle-même. Les deux écarts d'horloge manquaient encore — c'était la première lecture de cet environnement — : la revalidation suivante les portera.

**Une horloge qui ne compte peut-être pas le gel.** La minute de revalidation
se mesurait avec `Instant`, c'est-à-dire CLOCK_MONOTONIC. Lambda gèle un
environnement entre deux invocations, et personne — ni iOS, ni le vault — ne
savait si l'horloge de l'invité compte ce temps-là. S'il ne le comptait pas, un
environnement peu sollicité ne relirait presque jamais. #614 décide à l'heure
murale, ce qui ne coûte rien si la crainte était vaine, et ==garde les deux
écarts au journal== : la question se tranchera sur pièce, et non par
raisonnement.
