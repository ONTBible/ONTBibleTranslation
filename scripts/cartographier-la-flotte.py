#!/usr/bin/env python3
"""Relève où chaque agent se tient, et dit si le journal a pris du retard.

    ./scripts/cartographier-la-flotte.py             la carte, telle qu'elle est
    ./scripts/cartographier-la-flotte.py --comparer  ce qui a changé depuis le journal

## Pourquoi ce fichier existe

La carte de `SYNCHRONISATION.md` a été établie le 18 septembre 2026 en
interrogeant sept sessions une par une, puis en lisant l'état de Herdr pour
placer la huitième — qui ne peut envoyer aucun message.

**Ce travail ne doit pas se refaire.** Une carte recopiée à la main périme sans
que personne le voie : c'est exactement ce que le contrôle de concordance des
`SYNCHRONISATION.md` a été écrit pour empêcher sur un autre fichier, après que
la dérive eut tenu deux jours.

## Ce qu'il lit, et pourquoi c'est la bonne source

`~/.config/herdr/sessions/<session>/session.json` — la disposition que Herdr
persiste. Elle donne, pour chaque volet, son **dossier de lancement**, son
**moteur** et l'**identifiant de session de l'agent**.

C'est mieux que d'interroger les agents, pour trois raisons :

- **elle n'oublie personne.** Astra tourne sur codex et ne peut pas répondre ;
  elle est pourtant dans ce fichier ;
- **elle ne se trompe pas de mémoire.** Deux sessions ont affirmé ne pas voir
  leur place sans avoir lancé `env | grep HERDR` ; leurs réponses étaient
  argumentées et fausses ;
- **elle est une place, pas un processus.** Le nom change à un `/rename`, le
  socket est un PID, la référence change à une reconnexion. Le volet, non.

## Ce qu'il ne fait pas

**Il ne réécrit pas le journal.** Il dit ce qui a bougé ; c'est à un humain — ou
à la session qui tient le registre — de porter le changement, avec son récit.
Une carte qui se met à jour toute seule perd ce qui fait sa valeur : *pourquoi*
tel agent est là.

Et il ne relève **que ce qui dure** — espace, onglet, volet, moteur. Pas les
branches ni les PR : celles-ci bougent à l'heure, et ce sont des mesures, pas
une identité.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SESSIONS = Path.home() / ".config" / "herdr" / "sessions"
JOURNAL = Path(__file__).resolve().parent.parent / "SYNCHRONISATION.md"


def volets(session: str) -> list[dict]:
    """Chaque volet de la session, avec sa place et ce qui l'occupe."""
    fichier = SESSIONS / session / "session.json"
    if not fichier.exists():
        raise SystemExit(
            f"  Aucune session Herdr « {session} » sous {SESSIONS}.\n"
            f"  Sessions présentes : {', '.join(sorted(p.name for p in SESSIONS.iterdir()))}"
            if SESSIONS.exists()
            else f"  {SESSIONS} n'existe pas — Herdr n'est pas installé ici."
        )
    etat = json.loads(fichier.read_text(encoding="utf-8"))
    releve = []
    for espace in etat.get("workspaces", []):
        # Les index internes ne sont pas les numéros affichés : `public_*`
        # traduit. Ne jamais déduire un identifiant d'une position à l'écran —
        # dans « ONT App », l'onglet affiché en premier est `t3`.
        num_onglets = espace.get("public_tab_numbers", [])
        num_volets = espace.get("public_pane_numbers", {})
        for i, onglet in enumerate(espace.get("tabs", [])):
            for interne, volet in (onglet.get("panes") or {}).items():
                agent = volet.get("agent_session") or {}
                releve.append(
                    {
                        "espace": espace.get("custom_name") or espace["id"],
                        "onglet": onglet.get("custom_name") or "—",
                        "volet": f"{espace['id']}:p{num_volets.get(interne, '?')}",
                        "onglet_id": f"{espace['id']}:t{num_onglets[i]}"
                        if i < len(num_onglets)
                        else "?",
                        "moteur": agent.get("agent") or "—",
                        "dossier": volet.get("cwd") or "—",
                        "session": agent.get("value") or "",
                    }
                )
    return releve


def du_journal() -> set[str]:
    """Les volets que la table du journal déclare, lus dans sa colonne."""
    if not JOURNAL.exists():
        return set()
    texte = JOURNAL.read_text(encoding="utf-8")
    debut = texte.find("### Où chaque rôle se tient")
    if debut < 0:
        return set()
    fin = texte.find("\n#### ", debut)
    return set(re.findall(r"`(w[0-9A-Za-z]+:p\d+)`", texte[debut : fin if fin > 0 else len(texte)]))



def worktrees_reels() -> dict[str, str]:
    """Ce que `git worktree list` rend, pour les trois dépôts, chemin → branche."""
    import subprocess
    reels = {}
    for depot in ("ONTBibleTranslation", "ONTBibleApp", "ONTBibleWebapp"):
        racine = Path.home() / "ONTBible" / depot
        if not racine.exists():
            continue
        r = subprocess.run(
            ["git", "-C", str(racine), "worktree", "list", "--porcelain"],
            capture_output=True, text=True, check=False,
        )
        chemin = None
        for ligne in r.stdout.splitlines():
            if ligne.startswith("worktree "):
                chemin = ligne.split(" ", 1)[1]
            elif ligne.startswith("branch ") and chemin:
                reels[chemin] = ligne.split("/")[-1]
                chemin = None
            elif ligne.startswith("detached") and chemin:
                reels[chemin] = "(détaché)"
                chemin = None
    return reels


def worktrees_declares() -> dict[str, str]:
    """Ce que la table du journal déclare — sa première et sa deuxième colonne."""
    if not JOURNAL.exists():
        return {}
    texte = JOURNAL.read_text(encoding="utf-8")
    debut = texte.find("### Déclarer son worktree")
    if debut < 0:
        return {}
    fin = texte.find("\n#### Le contrôle", debut)
    zone = texte[debut : fin if fin > 0 else len(texte)]
    declares = {}
    # **La table ne déclare plus de branche, et le contrôle ne la compare pas.**
    # Trois sessions l'ont demandé le même jour : une table de branches serait
    # fausse dans l'heure, et un avertissement qu'on apprend à ne plus lire
    # abîme tous les autres. On lit donc la première colonne, et le « qui ».
    for m in re.finditer(r"^\| `([^`]+)` \| ([^|]+) \|", zone, re.M):
        declares[m.group(1)] = m.group(2).strip()
    return declares


def existe_au_distant(branche: str) -> bool:
    """Vrai si la branche vit encore au distant, dans l'un des trois dépôts."""
    import subprocess
    if branche in ("(détaché)", "—"):
        return True  # on ne juge pas ce qu'on ne peut pas interroger
    for depot in ("ONTBibleTranslation", "ONTBibleApp", "ONTBibleWebapp"):
        racine = Path.home() / "ONTBible" / depot
        if not racine.exists():
            continue
        r = subprocess.run(
            ["git", "-C", str(racine), "ls-remote", "--heads", "origin", branche],
            capture_output=True, text=True, check=False, timeout=30,
        )
        if r.stdout.strip():
            return True
    return False


POSTES = Path.home() / "ONTBible" / ".postes"


def postes_immediats() -> dict[str, str]:
    """Les postes déclarés dans `~/ONTBible/.postes` — hors de tout dépôt.

    ==Ce contrôle lisait la copie du journal DANS le worktree, et ce choix
    portait un défaut inverse.== Mesuré le 30 septembre 2026 :

        poste déclaré et fusionné      main a la ligne · contrôle muet · sûr
        poste déclaré, PR en attente   main n'a rien   · contrôle muet · EN DANGER
        poste jamais déclaré           main n'a rien   · contrôle crie · protégé

    ==Le cas dangereux et le cas sûr rendaient le même silence==, et le seul
    qui criait était celui où la session avait été négligente — donc celui où
    elle savait déjà. La garde protégeait qui n'en avait pas besoin et se
    taisait sur qui en aurait eu besoin : ==elle était rassurée par la chose
    même qui créait le risque==.

    ==Le fichier des postes n'appartient à aucune branche==, donc il sépare
    enfin les trois cas. Décision de l'auteur du 30 septembre 2026 : *le
    durable et l'immédiat n'ont pas à être le même artefact*.
    """
    if not POSTES.exists():
        return {}
    postes = {}
    for ligne in POSTES.read_text().splitlines():
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        champs = ligne.split("\t")
        if champs:
            postes[Path(champs[0]).name] = champs[1] if len(champs) > 1 else "—"
    return postes


def comparer_les_worktrees() -> int:
    """Dit ce que personne n'a déclaré, et ce qui est déclaré sans exister.

    **Le rapprochement se fait sur le nom de dossier, non sur le chemin
    complet.** La table est lisible par un humain et porte des chemins
    abrégés ; un rapprochement littéral signalerait à tort tout ce qui ne vit
    pas sous `~/ONTBible`.

    ==Deux sources, et elles ne répondent pas à la même question :==

        ~/ONTBible/.postes    l'IMMÉDIAT — hors de git, donc sans délai.
                              C'est lui qui décide si un poste est déclaré.
        SYNCHRONISATION.md    le DURABLE — il porte le pourquoi pour la
                              postérité, et il rattrape à la fusion.

    Un poste déclaré à l'immédiat et pas encore au durable n'est ==pas un
    manquement== : c'est l'état normal entre la création et la fusion de la PR.
    Il est dit, pas reproché.
    """
    bruts = worktrees_reels()
    reels = {Path(k).name: v for k, v in bruts.items()}
    immediat = postes_immediats()
    durable = {Path(k).name: v for k, v in worktrees_declares().items()}

    if not immediat and not durable:
        print("\n  Aucune déclaration, ni immédiate ni durable.\n")
        return 1

    muets = sorted(set(reels) - set(immediat))
    fantomes = sorted(set(immediat) - set(reels))
    en_retard = sorted((set(reels) & set(immediat)) - set(durable))

    if not (muets or fantomes):
        retard = (f" — {len(en_retard)} pas encore portés au journal"
                  if en_retard else "")
        print(f"\n  ✓ Les {len(reels)} worktrees sont déclarés{retard}.\n")
        if en_retard:
            for n in en_retard:
                print(f"    · {n:<32} {immediat[n]}")
            print("\n  C'est l'état normal entre la création et la fusion.\n")
        return 0

    print("\n  La déclaration des postes a pris du retard.\n")

    # **Les deux écarts ne se lisent pas de la même façon**, et c'est la
    # trouvaille des langues sources : on déclare une naissance, on ne déclare
    # pas une disparition. Celui qui devrait retirer la ligne est précisément
    # celui qui ignore que son worktree a disparu.
    for n in muets:
        print(f"    + {n:<32} existe, personne ne l'a déclaré  [{reels[n]}]")
        print("      → RAPPELER : python3 scripts/declarer-son-poste.py --poser \"…\"")
    for n in fantomes:
        print(f"    − {n:<32} déclaré par « {immediat[n]} », absent de git")
        print("      → DEMANDER, ne pas conclure : démonté à son insu, ou jamais")
        print("        vu de `git worktree list`")
    if en_retard:
        print("\n  Et ceux-ci sont déclarés, mais pas encore au journal — normal :\n")
        for n in en_retard:
            print(f"    · {n:<32} {immediat[n]}")

    print(
        "\n  Le « pourquoi » est la seule chose qu'aucun relevé ne produira\n"
        "  jamais. C'est pour elle que la déclaration existe.\n"
    )
    return 1


def _entree_dans_sa_branche(depot: str, numero: str) -> bool:
    """Dit si une PR ouverte porte sa propre entrée **dans son diff**.

    ==Les deux écarts ne se lisent pas au même endroit, et c'est structurel.==
    Une proposition *ouverte* vit dans sa branche : son entrée y est, et la
    branche d'intégration ne la connaît pas encore. Une proposition *fusionnée*
    n'a plus de branche du tout — son écart ne se mesure que sur l'intégration.

        ouverte, entrée manquante    se lit sur SA TÊTE
        fusionnée, dite « ouverte »  se lit sur L'INTÉGRATION

    Lire les deux au même endroit donne une mesure exacte d'un dépôt et fausse
    d'un projet : elle répond à *« que porte la branche d'intégration ? »* quand
    la question est *« l'autrice a-t-elle écrit son entrée ? »*.

    Formulé par la session du site, qui l'a rencontré sur sa propre PR le même
    jour qu'iOS, sur une autre. Ni l'une ni l'autre n'a pu conclure sans ouvrir
    le diff à la main — ce que cette fonction fait désormais pour elles.
    """
    import subprocess

    # `gh pr diff` ==n'accepte pas de pathspec== — « accepts at most 1 arg(s) ».
    # La première écriture en passait un, gh refusait, la fonction rendait
    # « pas d'entrée » et le correctif ne corrigeait rien. ==Un échec d'outil
    # déguisé en réponse.==
    #
    # ==Deux sessions y sont tombées le même soir, à une heure d'écart.== iOS
    # a lancé exactement `gh pr diff 344 -- PROPOSITIONS.md` pour savoir si
    # Android portait son entrée, et a reçu ==une sortie vide== : pas d'erreur,
    # pas de plainte, une réponse bien formée. Elle allait écrire à Android que
    # son entrée manquait.
    #
    # ==Ce qui l'a sauvée n'était pas une garde, c'était une contradiction.==
    # Elle avait sous les yeux un `gh pr view --json files` qui listait
    # `PROPOSITIONS.md` en tête : *le fichier est dans la PR* et *le diff de ce
    # fichier est vide* ne peuvent pas être vrais ensemble. D'où l'énoncé,
    # qu'elle formule et qui vaut bien au-delà d'ici :
    #
    #     Un échec d'outil déguisé en réponse ne se rattrape que par une
    #     seconde mesure qui le contredit. Seul, il est indiscernable d'un
    #     vrai « rien ».
    #
    # C'est pourquoi le `returncode != 0` ci-dessous signale au lieu de se
    # taire — mais il ne protège pas de ce cas-ci, où gh ==rend zéro== : la
    # seule parade était d'éprouver sur une PR dont on connaissait la réponse,
    # et c'est ce qui a été fait avant de commiter.
    r = subprocess.run(
        ["gh", "pr", "diff", numero],
        capture_output=True, text=True, check=False, timeout=45,
        env={**os.environ, "GH_REPO": f"ONTBible/{depot}"},
    )
    if r.returncode != 0:
        # **Un doute ne se tranche pas en faveur du silence.** Si l'on ne peut
        # pas lire la branche, on ne sait pas — et le contrôle signale, quitte
        # à le faire pour rien. Une garde qui se tait quand elle ignore est
        # pire qu'absente.
        return False
    return re.search(rf"^\+## #{numero}\b", r.stdout, re.M) is not None


def comparer_les_propositions() -> int:
    """Nomme les PR ouvertes qu'aucune entrée de `PROPOSITIONS.md` ne porte.

    **Il ne juge pas le contenu**, et c'est délibéré : personne ne peut écrire
    le « pourquoi » d'une PR qu'il n'a pas ouverte. Une entrée qui porte
    *« à écrire par qui l'a ouverte »* est donc complète au sens de ce
    contrôle — le trou y est déclaré, ce qui est déjà une information.
    """
    import subprocess

    manques: list[str] = []
    points_fixes: list[str] = []
    total = 0
    portees = 0
    for depot in ("ONTBibleTranslation", "ONTBibleApp", "ONTBibleWebapp"):
        racine = Path.home() / "ONTBible" / depot
        if not racine.exists():
            continue
        r = subprocess.run(
            ["gh", "pr", "list", "--state", "all", "--json",
             "number,title,state,mergedAt,headRefName", "--limit", "120"],
            capture_output=True, text=True, check=False, timeout=60,
            env={**os.environ, "GH_REPO": f"ONTBible/{depot}"},
        )
        perimees: list[tuple[str, str]] = []
        try:
            ouvertes = json.loads(r.stdout or "[]")
        except json.JSONDecodeError:
            print(f"  {depot} : impossible d'interroger les PR — ignoré")
            continue
        # **On lit la branche d'intégration, jamais le chemin nu.**
        #
        # Un chemin nu lit l'arbre courant, qui est sur la branche où il se
        # trouve — et là où l'on se tient n'est jamais la branche
        # d'intégration. Relevé par la session des langues sources après
        # qu'elle eut lu sa propre branche en croyant lire `main` ; je viens
        # de commettre la même faute sur cet outil-ci.
        base = {"ONTBibleApp": "device", "ONTBibleTranslation": "lambda-corpus"}.get(depot, "main")
        g = subprocess.run(
            ["git", "-C", str(racine), "show", f"origin/{base}:PROPOSITIONS.md"],
            capture_output=True, text=True, check=False, timeout=30,
        )
        texte = g.stdout if g.returncode == 0 else ""
        # Chaque entrée, avec l'état qu'elle déclare : `## #NNN` puis, dans son
        # bloc, une ligne `état  …`.
        entrees: dict[str, str] = {}
        for bloc in re.split(r"^## #", texte, flags=re.M)[1:]:
            num = re.match(r"(\d+)", bloc)
            etat = re.search(r"^ *état +(.+)$", bloc, re.M)
            if num:
                entrees[num.group(1)] = (etat.group(1).strip() if etat else "—")

        for pr in ouvertes:
            n = str(pr["number"])
            declare = entrees.get(n)
            if pr["state"] == "OPEN":
                total += 1
                if declare is None and _entree_dans_sa_branche(depot, n):
                    # **Le comportement prescrit, et il ressemblait au
                    # manquement.** `PROPOSITIONS.md` demande que l'entrée
                    # *voyage dans la PR qu'elle décrit* — c'est ce qui la rend
                    # gratuite. Elle est donc, par construction, invisible
                    # depuis la branche d'intégration jusqu'à la fusion.
                    #
                    # Ce contrôle criait dessus. Deux sessions l'ont relevé le
                    # même jour, séparément, et chacune a dû ouvrir le diff
                    # pour voir que l'autrice avait bien écrit son entrée.
                    portees += 1
                elif declare is None:
                    manques.append(f"+ {depot} #{n} — ouverte, aucune entrée · {pr['title'][:40]}")
            elif declare is not None and declare.startswith("ouverte"):
                # **Ici le contrôle conclut au lieu de demander**, et c'est ce
                # qui sépare ce registre de celui des worktrees : l'état d'une
                # PR se mesure sans ambiguïté — GitHub le dit. Là-bas une ligne
                # orpheline peut vouloir dire un démontage à l'insu de son
                # tenant ; ici non.
                #
                # Et le trou est le même des deux côtés : une PR se ferme CHEZ
                # GITHUB, rien ne passe par l'arbre, donc rien ne peut mettre à
                # jour la ligne au moment où elle cesse d'être vraie. Relevé
                # par la session des langues sources, dont deux PR ont été
                # fusionnées un samedi pendant son absence.
                quand = (pr.get("mergedAt") or "")[:10]
                etat = "fusionnée le " + quand if quand else pr["state"].lower()
                perimees.append((pr.get("mergedAt") or "",
                                 f"≠ {depot} #{n} — dit « ouverte », elle est {etat}"))

        # **Le registre a un point fixe, et « zéro écart » n'est pas
        # atteignable.** Relevé par iOS le 29 septembre 2026, en datant trois
        # entrées : sa propre PR d'entretien est née « ouverte », parce qu'une
        # entrée qui ==voyage dans la PR qu'elle décrit== est écrite avant sa
        # fusion et ne peut pas connaître sa date.
        #
        #     #345 date #343, #328, #326   →  #345 naît « ouverte »
        #     #346 daterait #345           →  #346 naîtrait « ouverte »
        #
        # ==La plus récemment fusionnée est donc indatable par construction :==
        # rien n'a fusionné après elle pour la dater. Toutes les autres, si —
        # elles relèvent du prochain lot, et celui-là est du vrai travail.
        #
        # ==On nomme le cas au lieu de relever le seuil.== Ne s'alarmer qu'à
        # partir de deux masquerait un oubli isolé ; distinguer *laquelle* est
        # structurelle ne masque rien, et ne coûte aucun état à tenir — c'est
        # la date de fusion, que GitHub donne déjà.
        #
        # C'est le prix de la règle qui fait voyager l'entrée avec sa PR, et
        # ==cette règle vaut mieux que ce qu'elle coûte== : elle est ce qui
        # rend l'entrée gratuite, donc ce qui fait qu'elle est écrite.
        #
        # ==La propriété est « la plus récemment fusionnée », pas « la dernière
        # PR d'entretien ».== La première formulation était trop étroite : ce
        # qui rend une entrée indatable n'est pas ==ce que sa PR faisait==,
        # c'est que ==rien n'a fusionné après elle==. La version large couvre
        # les deux cas, l'étroite un seul.
        #
        # ==Un faux positif transitoire est connu, et délibérément non
        # corrigé.== Quand deux PR fusionnent à quelques minutes d'écart — ce
        # qui arrive tous les jours ici —, seule la seconde est marquée point
        # fixe, et la première paraît un écart réel ==alors que personne n'a eu
        # l'occasion de la dater==. Il se résorbe au prochain lot.
        #
        # Le raffinement exact existe et se calcule sans état — *est point fixe
        # toute PR fusionnée après le dernier lot de datation*, repérable par
        # `git log -S "état         fusionnée" -- PROPOSITIONS.md`. ==Il n'est
        # pas retenu== : il coûte dix lignes là où la règle actuelle en tient
        # une, et son faux positif va ==dans le sens qu'on vient d'arbitrer== —
        # signaler plutôt que taire. Écrit ici par iOS, qui l'a trouvé et
        # déconseillé, ==pour qu'il ne soit pas repris pour un défaut== dans
        # trois semaines.
        if perimees:
            perimees.sort(key=lambda x: x[0])
            points_fixes.append(perimees[-1][1] + "  ← le point fixe")
            manques.extend(ligne for _, ligne in perimees[:-1])

    porte = (f" — dont {portees} dont l'entrée voyage encore dans sa PR"
             if portees else "")
    def dire_les_points_fixes() -> None:
        if not points_fixes:
            return
        print("\n  Et le plancher, qui n'est pas un écart :\n")
        for pf in points_fixes:
            print(f"    {pf}")
        print(
            "\n  ○  L'entrée voyage dans sa PR, donc elle est écrite AVANT sa\n"
            "     fusion : la dernière fusionnée ne peut pas se dater elle-même.\n"
            "     Le prochain lot la datera et laissera la sienne ouverte.\n"
        )

    if not manques:
        print(f"\n  ✓ Les {total} propositions ouvertes sont inscrites"
              f" et à jour{porte}.")
        dire_les_points_fixes()
        if not points_fixes:
            print()
        return 0

    print(f"\n  {len(manques)} écart(s), sur {total} propositions"
          f" ouvertes{porte} :\n")
    for m in manques:
        print(f"    {m}")
    dire_les_points_fixes()
    print(
        "\n  +  RAPPELER : le « pourquoi » et le « ce que ça engage » ne se\n"
        "     devinent pas — à écrire par celle qui l'a ouverte.\n"
        "  ≠  METTRE À JOUR l'état et la date. On ne retire pas une entrée\n"
        "     fusionnée : c'est l'histoire, et elle sert.\n"
    )
    return 1


def main() -> int:
    parseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parseur.add_argument("--session", default="ont", help="la session Herdr à relever")
    parseur.add_argument(
        "--propositions",
        action="store_true",
        help="nommer les PR ouvertes sans entrée dans PROPOSITIONS.md",
    )
    parseur.add_argument(
        "--worktrees",
        action="store_true",
        help="comparer la table des worktrees du journal à la réalité",
    )
    parseur.add_argument(
        "--comparer",
        action="store_true",
        help="dire ce qui a bougé depuis la table du journal",
    )
    args = parseur.parse_args()

    if args.propositions:
        return comparer_les_propositions()

    if args.worktrees:
        return comparer_les_worktrees()

    releve = volets(args.session)
    if not args.comparer:
        print(f"\n  Session Herdr « {args.session} » — {len(releve)} volets\n")
        largeur = max(len(v["espace"]) for v in releve)
        for v in sorted(releve, key=lambda x: x["volet"]):
            print(
                f"  {v['volet']:<8} {v['espace']:<{largeur}}  {v['onglet']:<12} "
                f"{v['moteur']:<7} {v['dossier']}"
            )
        print()
        return 0

    # **Le critère est le dossier, non la présence d'un agent.**
    #
    # Il a d'abord été « un volet sans agent n'est pas un rôle », pour écarter
    # le shell de l'auteur. C'était faux, et la première utilisation réelle l'a
    # montré : quand un espace vient d'être ouvert, son volet **n'a pas encore
    # d'agent attaché** — et il disparaissait donc de la comparaison, au moment
    # précis où il fallait le voir.
    #
    # Une garde qui se tait sur le cas neuf est une garde qui se tait quand on
    # a besoin d'elle. Le dossier, lui, dit tout de suite si le volet appartient
    # au projet.
    racine = Path.home() / "ONTBible"
    vivants = {
        v["volet"]
        for v in releve
        if v["dossier"] != "—" and Path(v["dossier"]) == racine
        or v["dossier"] != "—" and racine in Path(v["dossier"]).parents
    }
    ecrits = du_journal()
    if not ecrits:
        print("\n  Le journal ne porte aucune carte — rien à comparer.\n")
        return 1

    apparus = sorted(vivants - ecrits)
    disparus = sorted(ecrits - vivants)
    if not apparus and not disparus:
        print(f"\n  ✓ La carte du journal est à jour — {len(vivants)} volets.\n")
        return 0

    print("\n  La carte du journal a pris du retard.\n")
    for v in apparus:
        d = next(x for x in releve if x["volet"] == v)
        print(f"    + {v:<8} « {d['espace']} / {d['onglet']} »  {d['moteur']}")
    for v in disparus:
        print(f"    − {v:<8} déclaré au journal, absent de Herdr")
    print(
        "\n  Le porter à la main, avec son récit : une carte qui se met à jour\n"
        "  seule perd ce qui fait sa valeur — pourquoi tel agent est là.\n"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
