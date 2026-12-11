# 11 décembre 2026, midi — l'atelier est servi depuis S3, et pousser n'est plus publier

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, midi — l'atelier est servi depuis S3, et pousser n'est plus publier », partie 1. Empreinte de la section : `3e545c9a3ddab45e`. Régénérer : `python3 knowledge/decouper.py`.*

**Ce qui traverse** : le backend sert chaque canal de l'atelier depuis un objet
S3, et non plus depuis le seul zip de la Lambda. App #606, en production depuis
11:21Z. ==Une publication atteint les lecteurs dans la minute, sans
redéploiement== ; un déploiement embarque toujours les deux paquets dans le zip,
en repli si S3 était injoignable.

    canal     branche du dépôt privé    objet S3
    publié    lambda-atelier            lambda-atelier/atelier.json.gz
    essai     lambda-atelier-essai      lambda-atelier-essai/atelier.json.gz

| dépôt | ce que ça engage |
|---|---|
| `ONTBibleTranslation` | ==pousser sur une branche du dépôt privé ne change plus rien pour les lecteurs== : le canal suit quand on le publie — `empaqueter-l-atelier.sh`, puis `publish-workshop.sh <canal>`. Une promotion se termine donc par la publication du canal publié. Écrit dans le `PRIVE.md` du dépôt privé |
| `ONTBibleApp` | #606 : le port `WorkshopStore` et son adaptateur S3 — une copie par canal, revalidée par ETag toutes les 60 s, des délais de 2 et 3 s, le paquet servi gardé sur toute erreur. Les cliquets de l'empaquetage, de la publication et du déploiement lisent le servi de chaque canal, et un paquet ne part que sur le canal de sa branche. #612 : les scripts prennent l'identité AWS du projet. #614 : chaque revalidation se dit au journal, et la minute se compte à l'heure murale. Le droit S3 d'`ont-app` vit dans `ont-deploy`, à côté de celui du site |
| `ONTBibleWebapp` | rien à porter pour qu'il continue de marcher, constaté avec la session du site : il n'appelle `/atelier` nulle part. Son écran `/admin` ==ne propose pas encore le droit `atelier-essai` à l'octroi==, et c'est sans danger — *« If the backend gains a key, the screen simply does not offer it yet »* ; `granted_with` conserve les clés qu'il n'affiche pas. L'y ajouter revient au porteur de `/admin` (PRO-269) |
