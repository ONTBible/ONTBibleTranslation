# 11 décembre 2026, midi — l'atelier est servi depuis S3, et pousser n'est plus publier

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, midi — l'atelier est servi depuis S3, et pousser n'est plus publier », partie 3. Empreinte de la section : `3e545c9a3ddab45e`. Régénérer : `python3 knowledge/decouper.py`.*

**Un relevé qui garde trois lignes ne prouve pas l'étape d'avant.**
`deployer-backend.sh` ne garde de `terraform apply` que `tail -3`, c'est-à-dire
les sorties ; la ligne « Apply complete » passe avant elles. Le plan complet,
refait juste après avec l'environnement exact du script, a rendu « No changes »
: c'est lui la preuve, pas le relevé.
