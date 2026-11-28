# DOCUMENT DE RÉFÉRENCE COMPLET POUR LA TRADUCTION AUTONOME

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « DOCUMENT DE RÉFÉRENCE COMPLET POUR LA TRADUCTION AUTONOME », partie 2. Empreinte de la section : `c3080201adafe5fb`. Régénérer : `python3 knowledge/decouper.py`.*

> ## Deux crochets git tournent ici, et la garde n'est pas eux
>
> `scripts/crochets/` porte deux crochets, versionnés pour être relus et
> corrigés comme le reste. **Git ne les installe jamais tout seul** — un dépôt
> cloné ne doit pas pouvoir exécuter du code à l'insu de qui le clone, et
> `.git/hooks` n'est donc pas versionnable. La pose est une commande :
>
>     python3 scripts/crochets/poser.py --dire    l'état, sans rien écrire
>     python3 scripts/crochets/poser.py           pose ce qui manque
>
> | crochet | ce qu'il refuse |
> |---|---|
> | `commit-msg` | un trailer Claude dans le message — consigne de l'auteur du 7 septembre 2026 |
> | `pre-commit` | un commit qui périmerait `DECISIONS.md` |
>
> **La garde est la CI, pas eux.** Elle tourne sur chaque pull request, chez
> tout le monde, et c'est elle qui décide. Ces crochets ne font qu'annoncer à la
> seconde ce qu'elle dirait vingt minutes après la poussée. **Un crochet absent
> ne crée donc aucun trou** — il coûte un aller-retour de PR rouge, pas de la
> sûreté. Le jour où quelque chose reposerait sur l'un d'eux, ce serait un défaut
> de conception.
>
> **Une pose couvre toutes les sessions**, les worktrees partageant le même
> dossier git. C'est commode, et ça demande d'être dit : poser un crochet change
> le comportement du commit de six voisins qui ne l'ont pas installé.
>
> **Et `DECISIONS.md` se réengendre, il ne se recopie pas.** Il compte aussi les
> fichiers du vault et les fiches — donc **ajouter une fiche suffit à le
> périmer**, sans qu'aucune ligne datée soit en cause. Trois pull requests de
> deux sessions ont rougi là-dessus le 18 septembre 2026, et le premier
> diagnostic — « une ligne datée » — était trop étroit : il couvrait les trois
> cas par coïncidence et laissait dehors le plus fréquent.
>
> **Et il n'est pas seul : `passages/` se réengendre aussi.** `knowledge/decouper.py`
> partage les sections du journal en passages dérivés, et la CI vérifie qu'ils
> disent encore ce que leur source dit. **Ce n'est pas une ligne datée qui le
> périme, c'est une longueur** : une section qui franchit le seuil de partage
> réclame soudain un passage de plus, qui n'existe pas.
>
> Le mode d'échec est donc *épisodique*, et c'est ce qui le rend difficile à
> attribuer plutôt que l'inverse — une entrée plus courte n'aurait rien produit.
> Relevé le 28 novembre 2026 sur la PR #125, qui a rougi en réclamant deux
> passages absents **de `main` aussi** : la mesure ne séparait rien tant qu'on
> regardait les fichiers. Elle a tranché en construisant les deux états —
> `origin/main` rendait 67 passages et aucun absent, la branche 69 dont deux
> manquants.
>
>     python3 knowledge/decouper.py --verifier    ce qui manque, sans rien écrire
>     python3 knowledge/decouper.py               réengendre
>
> **La règle est celle de `DECISIONS.md`, et elle vaut pour les deux :** un
> artefact engendré ne se corrige pas à la main et ne se fusionne pas à la main.
> Tout conflit sur l'un des deux est faux — on réengendre, on commite, on ne
> lit pas le diff pour choisir un côté.
