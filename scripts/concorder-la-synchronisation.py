#!/usr/bin/env python3
"""Éprouve que les quatre `SYNCHRONISATION.md` sont bien le même fichier.

    ./scripts/concorder-la-synchronisation.py                  dit ce qui diverge
    ./scripts/concorder-la-synchronisation.py --aligner-la-racine App

Rend **1** dès qu'une copie s'écarte, pour qu'un enchaînement s'arrête dessus.

## Pourquoi ce contrôle existe

`SYNCHRONISATION.md` se déclare identique partout où il se trouve — à la racine
`~/ONTBible/` et dans chacun des trois dépôts. C'était une promesse que **rien
ne tenait** : aucun outil ne comparait les copies, et une divergence ne se voit
depuis aucune d'elles. Chacune a l'air cohérente toute seule.

Le 25 août 2026, toute la section « `git worktree` » a disparu de l'app. Elle
n'avait pas été supprimée : trois entrées de journal avaient été écrites dans la
copie de **la racine**, puis recopiées vers les dépôts. La recopie n'a rien
perdu — elle a **imposé un état périmé**. La dérive a tenu deux jours sans que
personne ne la voie.

Trois règles écrites ne l'avaient pas empêchée. Une quatrième n'y ferait rien :
ce qui manquait n'était pas une consigne mais un **contrôle** — quelque chose
qui ne peut pas oublier de regarder.

## La racine est le point faible, et ce n'est pas un hasard

Les copies des dépôts sont versionnées : une fusion les met à jour, un `pull`
les rattrape, une revue les regarde. Celle de la racine n'a rien de tout cela —
`~/ONTBible/` n'est pas un dépôt. Elle ne peut donc que **prendre du retard**,
jamais en rattraper toute seule.

D'où deux conséquences, qui sont l'essentiel de ce fichier :

- **la racine ne vote jamais** dans le décompte de la version majoritaire. Son
  accord ne prouve rien, et un décompte naïf prend racine + un dépôt en retard
  contre deux dépôts à jour, puis désigne le contenu périmé comme référence.
  C'est exactement l'erreur qu'un premier relevé a commise le 25 août ;
- **elle s'aligne en dernier**, depuis un dépôt nommé — `--aligner-la-racine`.
  Le sens est dans l'argument, il ne se devine plus. Et la commande **refuse de
  s'exécuter** tant que les dépôts ne concordent pas entre eux : tant qu'ils
  diffèrent, aucun ne fait autorité, et aligner sur l'un reviendrait à trancher
  entre eux par un vote — ce que la majorité fait mal pendant une propagation.

## L'octet décide, les titres expliquent

Deux mesures, et il faut les deux.

L'**empreinte** est le verdict : c'est la seule qui prouve que deux fichiers
sont le même. Mais elle dit « ça diffère » et se tait sur le reste.

Les **titres** — les `##` et `###`, l'unité à laquelle ce document s'écrit —
disent *quoi*. Et ils se rapportent en nommant **qui porte quoi**, jamais ce qui
manque à chacun : sur une section renommée, la seconde formulation annonce que
les trois dépôts ont perdu un titre, alors que l'ancien nom ne survit qu'à la
racine. Le rapport accuse alors les copies à jour.

Seuls, les titres laisseraient passer deux copies aux mêmes sections et au texte
différent — une phrase de la règle réécrite d'un côté. Le contrôle le nomme
quand il l'aperçoit, plutôt que de laisser croire que tout va bien.

## Il balaie, il ne tient pas de liste — et c'est la seule façon d'être exhaustif

Une liste en dur des trois dépôts paraît plus sûre. Elle ne l'est pas : elle
manque **les worktrees**, et depuis qu'ils sont la règle il y en a toujours
plusieurs. Une première version de ce contrôle, écrite ailleurs avec une liste
de quatre chemins, annonçait « les trois dépôts concordent » à un moment où les
deux pièges qu'on était en train de documenter n'existaient **que** dans des
worktrees. Un contrôle qui rassure sur son angle mort est pire que pas de
contrôle.

Et le balayage n'est pas seulement plus large : il est **complet**, et ça se
démontre. Le site dépend du pipeline de l'app par un chemin relatif —
`../ONTBibleApp/pipeline` —, donc un worktree monté hors de `~/ONTBible/` ne
compile pas : `cargo metadata` échoue avant tout le reste. Tout arbre de travail
utilisable est donc, par construction, un voisin des autres sous ce dossier.

D'où la propriété, qui n'est plus une heuristique : **ce que le balayage ne voit
pas ne compile pas, donc n'existe pas comme exemplaire de travail**. Un worktree
posé ailleurs n'est pas un exemplaire qu'on rate — c'est un exemplaire dont
personne ne peut se servir.

## Ce qu'il lit

Pour chaque dépôt, **deux états**, parce qu'ils ne répondent pas à la même
question :

- l'état **publié** — `origin/dev` pour l'app, `origin/lambda-corpus` pour le
  vault, `origin/main` pour le site. C'est lui qui fait foi entre les dépôts : ce qui est fusionné est ce que
  la personne suivante recevra ;
- le fichier **sur le disque**, qui est ce qu'une session lit *maintenant* — et
  qui peut être une branche en cours, ou un worktree sur une autre branche.

## Le verdict dit ce qu'il a mesuré

Il compare le **publié**, et sa conclusion doit le rappeler — sans quoi elle
promet plus que la mesure.

« Les 7 exemplaires concordent » n'était pas faux : les exemplaires publiés
concordaient. Mais le tableau, juste au-dessus, signalait trois copies en
`disque ≠ origin/…` — trois sessions avec du travail commité et non poussé. La
phrase répondait à une question plus étroite que celle qu'on croit poser, et
c'est ce qui la rend piégeuse : ==un verdict exact sur une question qu'on n'avait
pas posée== se relit moins bien qu'une erreur.

La conclusion distingue donc les deux, et nomme les copies concernées. Le
contrôle rend toujours `0` — un travail en cours n'est pas une divergence, c'est
du travail en cours.

## Ce qu'il ne fait pas

Aligner deux dépôts. C'est un geste de dépôt : ça passe par une branche et une
PR dans chacun, parce que c'est là que ça se regarde. La racine seule s'écrit
d'ici, puisque rien d'autre ne l'atteint.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

FICHIER = "SYNCHRONISATION.md"

# Le dépôt, et la branche où son exemplaire fait foi. L'app intègre sur `dev` —
# `app-store` y est l'App Store, plusieurs promotions en retard. Le vault a
# renommé `main` en `lambda-corpus` le 11 décembre 2026.
BRANCHES = {
    "ONTBibleApp": "dev",
    "ONTBibleTranslation": "lambda-corpus",
    "ONTBibleWebapp": "main",
}


def racine() -> Path:
    """`~/ONTBible/` — le dossier qui tient les dépôts côte à côte.

    Remontée depuis le script plutôt qu'écrite en dur : le vault peut être monté
    ailleurs, ou lu depuis un worktree.
    """
    return Path(__file__).resolve().parent.parent.parent


def exemplaires(base: Path) -> list[Path]:
    """Les dossiers dont la copie se compare : la racine, ses enfants, et les
    arbres de travail rangés **un cran plus bas**.

    ## Pourquoi un cran de plus

    Jusqu'au 10 décembre 2026, seuls les enfants directs de `~/ONTBible/`
    étaient lus. Des sessions ont commencé à ranger leurs worktrees dans un
    sous-dossier — `admin/ONTBibleWebapp-admin` —, et ceux-là n'entraient plus
    dans le relevé : une divergence introduite depuis eux n'était vue par
    personne avant d'atteindre `main`, c'est-à-dire le trou exact que ce
    contrôle existe pour fermer. *Un contrôle qui ne regarde qu'un niveau de
    dossiers mesure l'habitude, pas l'arborescence.* (PRO-274)

    ## Ce qui est retenu en bas, et pourquoi pas davantage

    Un dossier du second niveau n'entre que s'il porte `SYNCHRONISATION.md`
    **et** un `.git` : c'est la marque d'un arbre de travail, et le nom n'en dit
    rien — chaque session choisit le sien. Une copie égarée sans `.git` n'est
    qu'un fichier, et la compter ferait voter une sauvegarde.

    On ne descend **ni dans un dossier caché**, ni **à l'intérieur d'un arbre de
    travail** : sous un dépôt, un `SYNCHRONISATION.md` est un fichier du dépôt,
    pas un exemplaire de plus — et parcourir `ONTBibleApp` en entier coûterait
    un relevé lent pour ne rien trouver.

    Le premier niveau reste tel qu'il était, sans exiger de `.git` : la racine
    et ses voisins immédiats se lisent comme avant, et un exemplaire qui n'est
    pas un dépôt y est rapporté comme tel.
    """
    trouves = [base] if (base / FICHIER).exists() else []
    enfants = sorted(d for d in base.iterdir() if d.is_dir())
    trouves += [d for d in enfants if (d / FICHIER).exists()]
    for d in enfants:
        if d.name.startswith(".") or (d / ".git").exists() or (d / FICHIER).exists():
            continue
        try:
            dessous = sorted(p for p in d.iterdir() if p.is_dir() and not p.name.startswith("."))
        except OSError:
            continue
        trouves += [p for p in dessous if (p / FICHIER).exists() and (p / ".git").exists()]
    return trouves


def git(depot: Path, *args: str) -> str | None:
    """La sortie de `git`, ou `None` si la commande échoue.

    Échouer est ordinaire ici — pas d'amont, branche détachée, fichier absent de
    la révision demandée. On veut le silence, pas une exception.
    """
    fait = subprocess.run(
        ["git", "-C", str(depot), *args], capture_output=True, text=True
    )
    return fait.stdout if fait.returncode == 0 else None


def empreinte(contenu: str | None) -> str:
    if contenu is None:
        return "—"
    return hashlib.sha256(contenu.encode("utf-8")).hexdigest()[:12]


TITRE = re.compile(r"^(#{2,3}) ")

# Une entrée locale : son titre se termine par `*(local)*`.
#
# **La marque est dans le titre, et c'est ce qui rend le contrôle sûr.** Enfouie
# dans le corps, elle obligerait à lire le texte pour savoir ce qu'on compare —
# et un contrôle qui doit lire pour savoir quoi mesurer finit par se tromper.
LOCALE = re.compile(r"\*\(local\)\*\s*$")


def tronc(texte: str) -> str:
    """Le fichier privé de ses entrées locales — ce qui doit être identique.

    Une entrée court de son titre jusqu'au titre suivant **de niveau égal ou
    supérieur** : un `###` local emporte ses sous-titres `####`, et s'arrête au
    `###` ou au `##` qui suit. Découper au titre suivant *quel qu'il soit*
    couperait l'entrée en deux et laisserait sa fin dans le tronc.
    """
    lignes = texte.splitlines()
    garde, i = [], 0
    while i < len(lignes):
        m = TITRE.match(lignes[i])
        if m and LOCALE.search(lignes[i]):
            niveau = len(m.group(1))
            i += 1
            while i < len(lignes):
                s = TITRE.match(lignes[i])
                if s and len(s.group(1)) <= niveau:
                    break
                i += 1
            # La ligne vide qui précédait le titre retiré reste, et deux entrées
            # locales à la suite en laisseraient deux : on normalise en sortie.
            continue
        garde.append(lignes[i])
        i += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(garde)) + "\n"


def locales(texte: str) -> list[str]:
    """Les titres des entrées locales, dans l'ordre."""
    return [l.strip() for l in texte.splitlines()
            if TITRE.match(l) and LOCALE.search(l)]


def titres(texte: str) -> list[str]:
    """Les sections et les entrées de journal, dans l'ordre du fichier."""
    return [l.strip() for l in texte.splitlines() if TITRE.match(l)]


class Copie:
    """Une copie du fichier : ce qu'elle porte sur le disque, et ce qui fait foi."""

    def __init__(self, dossier: Path, base: Path) -> None:
        # Le chemin relatif, et non le seul nom : deux sous-dossiers peuvent
        # ranger un worktree du même nom. Pour un enfant direct, c'est le nom.
        self.nom = str(dossier.relative_to(base)) if dossier != base else "racine"
        self.disque = (dossier / FICHIER).read_text(encoding="utf-8")

        self.dossier = dossier
        self.depot = (dossier / ".git").exists()
        self.publie = None
        self.branche = None
        # Deux dossiers peuvent être **le même dépôt** : un worktree partage le
        # `.git` de son arbre principal. C'est leur `--git-common-dir` qui les
        # réunit, et sans ça le contrôle compte deux fois une même autorité —
        # et laisse un worktree sur une branche en cours servir de référence.
        commun = git(dossier, "rev-parse", "--path-format=absolute", "--git-common-dir")
        self.depot_reel = Path(commun.strip()).parent.name if commun else self.nom

        if self.depot:
            self.branche = BRANCHES.get(self.depot_reel, "main")
            git(dossier, "fetch", "-q", "origin", self.branche)
            self.publie = git(dossier, "show", f"origin/{self.branche}:{FICHIER}")

    @property
    def entier(self) -> str:
        """Le fichier tel qu'il est — publié s'il l'est, sinon le disque."""
        return self.publie if self.publie is not None else self.disque

    @property
    def foi(self) -> str:
        """Ce qui doit être identique partout : le **tronc commun**.

        Décision de l'auteur du 7 septembre 2026 — le journal a deux régimes, et
        seul le tronc traverse. Comparer les fichiers entiers ferait passer pour
        une divergence ce qu'un dépôt a délibérément gardé pour lui, et la seule
        façon d'y mettre fin serait d'importer chez les autres un changelog
        qu'ils n'ont pas à porter.
        """
        return tronc(self.entier)

    @property
    def locales(self) -> list[str]:
        """Les entrées que ce dépôt garde pour lui.

        **Elles vivent à côté, plus dedans.** Le journal est devenu une copie
        engendrée depuis le vault : ce qui n'appartient qu'à un dépôt a dû
        sortir du fichier propagé, sinon la première propagation l'effaçait.

        Lire `SYNCHRONISATION.md` seul rendrait donc `0` partout — et ce zéro
        serait **muet** : il ne dirait pas « ce dépôt n'a pas d'entrée locale »
        mais « je ne regarde plus là où elles sont ». C'est la propriété que ce
        script s'était donnée le 7 septembre 2026 — *comptées et rapportées par
        dépôt, jamais tues* — et elle serait morte sans que rien ne le signale.

        On garde la lecture de l'ancien emplacement : une copie pas encore
        migrée doit continuer d'être comptée, et non disparaître du rapport le
        jour où le mécanisme se pose.
        """
        dedans = locales(self.entier)
        voisin = self.dossier / "SYNCHRONISATION-locale.md"
        if not voisin.exists():
            return dedans
        try:
            return dedans + locales(voisin.read_text(encoding="utf-8"))
        except OSError:
            return dedans

    def situation(self) -> str:
        if not self.depot:
            return "pas un dépôt — rien ne la met à jour"
        remarques = []
        if self.depot_reel != self.nom:
            remarques.append(f"worktree de {self.depot_reel}")
        if self.publie is None:
            remarques.append(f"origin/{self.branche} illisible")
        elif empreinte(self.publie) != empreinte(self.disque):
            sur = (git(self.dossier, "rev-parse", "--abbrev-ref", "HEAD") or "?").strip()
            remarques.append(f"disque ≠ origin/{self.branche} (sur {sur})")
        return ", ".join(remarques) or f"origin/{self.branche}"


def expliquer(temoin: Copie, ecartee: Copie) -> None:
    """Dire par les titres ce que l'empreinte a seulement signalé.

    Le premier argument est un **point de vue**, pas une autorité : quand les
    dépôts divergent, il n'y a pas de référence, et l'écart doit bien se montrer
    depuis quelque part. L'en-tête nomme les deux côtés pour cette raison.
    """
    a, b = titres(temoin.foi), titres(ecartee.foi)
    lignes_a, lignes_b = temoin.foi.splitlines(), ecartee.foi.splitlines()
    seuls_ici = [t for t in b if t not in a]
    manquants = [t for t in a if t not in b]

    print(f"  ── {ecartee.nom} vs {temoin.nom}")
    if not seuls_ici and not manquants:
        # Mêmes titres — mais « mêmes » de deux façons très différentes, et le
        # contrôle disait la mauvaise. La comparaison ci-dessus est **ensembliste**
        # (`t not in a`) : elle ne voit pas l'ordre. Deux copies portant les mêmes
        # entrées de journal **dans un ordre différent** lui paraissaient donc
        # avoir « un paragraphe réécrit », avec un écart de zéro ligne — un
        # diagnostic faux, sur un écart réel.
        #
        # Le cas n'est pas théorique. Il se produit dès que deux PR portant
        # chacune une entrée fusionnent dans un ordre différent selon les
        # dépôts : chaque copie est en ordre d'insertion **chez elle**, et les
        # trois divergent sans que personne n'ait rien écrit de travers.
        if a != b:
            print("     mêmes titres, **ordre différent** — aucune entrée n'est")
            print("     perdue, elles ne se suivent pas dans le même ordre. C'est")
            print("     ce qui arrive quand deux PR de journal fusionnent dans un")
            print("     ordre différent d'un dépôt à l'autre : chacune est en")
            print("     ordre d'insertion chez elle, et les copies divergent.")
            for rang, (x, y) in enumerate(zip(a, b), 1):
                if x != y:
                    print(f"     à partir du {rang}ᵉ titre :")
                    print(f"         {temoin.nom} → {x}")
                    print(f"         {ecartee.nom} → {y}")
                    break
            print()
            return
        ecart = len(lignes_b) - len(lignes_a)
        print("     mêmes titres, même ordre, texte différent — le changement est")
        print("     **dans** une section : un paragraphe ajouté, retiré ou")
        print(f"     réécrit. ({ecart:+d} ligne{'s' if abs(ecart) > 1 else ''})")
        print()
        return
    for t in manquants:
        print(f"     {ecartee.nom} ne porte pas :\n         {t}")
    for t in seuls_ici:
        print(f"     {ecartee.nom} porte, {temoin.nom} non :\n         {t}")
    print()


def divergence(votants: list[Copie]) -> int:
    """Les dépôts ne s'accordent pas : dire qui porte quoi, sans élire personne.

    C'est le cas que le décompte majoritaire rendait faux. Pendant une **fenêtre
    de propagation** — une entrée portée dans un dépôt et pas encore dans les
    autres —, le dépôt en avance est minoritaire, donc la majorité est l'ancienne
    version. Le rapport désignait alors le retard comme référence, et sa dernière
    ligne proposait d'y figer la racine.

    Le remède n'est pas un meilleur décompte : il n'y a **rien à décompter**. Un
    contrôle qui ne peut pas trancher doit le dire, pas voter.
    """
    lots: dict[str, list[Copie]] = {}
    for c in votants:
        lots.setdefault(empreinte(c.foi), []).append(c)
    # Le plus tenu d'abord, puis le nom : deux exécutions disent la même chose.
    ordonnes = sorted(lots.values(), key=lambda g: (-len(g), g[0].nom))

    print(f"\n{len(ordonnes)} versions chez les dépôts — ils divergent.")
    print("**Aucune référence** : tant qu'ils diffèrent, aucun ne fait autorité.\n")
    for lot in ordonnes:
        print(
            f"  {empreinte(lot[0].foi)}  {len(lot[0].foi.splitlines()):>4} lignes   "
            f"{', '.join(c.nom for c in lot)}"
        )
    print()

    # Un écart se montre depuis quelque part — mais ce point de vue n'élit rien.
    # L'en-tête « X vs Y » nomme les deux côtés.
    #
    # Il disait aussi que « seul X porte » se lisait dans les deux sens, et
    # c'était faux. Le fait est **relatif à la paire** ; le mot « seul » est
    # **absolu**. Le 9 décembre 2026, le rapport a annoncé le même titre —
    # « ### 28 novembre 2026 — un veilleur qui rougit » — comme « seul porté »
    # par le vault à la ligne 283 et par le site à la ligne 443. Les deux
    # énoncés étaient justes dans leur paire, et leur conjonction est
    # impossible. Le titre est dans les deux fichiers, vérifié à la ligne.
    #
    # Personne ne lit un rapport de cinq cents lignes en gardant son en-tête
    # en tête : on en lit la fin. Une formulation qui n'est vraie qu'avec son
    # contexte sera donc lue sans lui, et elle mentira. Le rendu nomme
    # maintenant les deux dépôts dans la ligne même, comme « X ne porte pas »
    # le faisait déjà — aucune information de plus, aucun mot absolu.
    temoin = ordonnes[0][0]
    for lot in ordonnes[1:]:
        expliquer(temoin, lot[0])

    print("Porter ce qui manque dans chaque dépôt, par une branche et une PR.")
    print("Jamais l'inverse : recopier depuis la racine impose son retard aux")
    print("autres — c'est ce qui a effacé la section du worktree le 25 août.")
    print()
    print("La racine s'alignera quand les dépôts concorderont, pas avant :")
    print("--aligner-la-racine refuse de s'exécuter tant qu'ils divergent.")
    return 1


def rapporter(copies: list[Copie]) -> int:
    largeur = max(len(c.nom) for c in copies)
    print(f"Les copies de {FICHIER} sous {racine()}\n")
    print("  L'empreinte porte sur le **tronc commun** — le fichier privé de ses")
    print("  entrées locales, qui sont marquées `*(local)*` dans leur titre et")
    print("  comptées à part. Voir « Tronc commun et entrées locales ».\n")
    for c in copies:
        # **Les entrées locales se comptent, elles ne se taisent pas.** Une
        # entrée locale est une décision, pas un accident : si le contrôle les
        # retirait en silence, la marque deviendrait un moyen de sortir du champ
        # de la mesure, et personne ne verrait un dépôt s'en donner trente.
        n = len(c.locales)
        marque = f"  +{n} locale{'s' if n > 1 else ''}" if n else ""
        print(
            f"  {c.nom:<{largeur}}  {empreinte(c.foi)}  "
            f"{len(titres(c.foi)):>2} titres  {len(c.foi.splitlines()):>4} lignes"
            f"{marque}   {c.situation()}"
        )

    porteuses = [c for c in copies if c.locales]
    if porteuses:
        print("\n  Entrées locales — hors du tronc commun, et c'est voulu :")
        # Un dépôt et ses worktrees portent le même fichier : on ne répète pas.
        vues: set[str] = set()
        for c in porteuses:
            if c.depot_reel in vues:
                continue
            vues.add(c.depot_reel)
            print(f"    {c.depot_reel} — {len(c.locales)}")
            for titre in c.locales:
                print(f"      {titre.lstrip('#').strip()[:88]}")

    votants = [c for c in copies if c.vote] or [c for c in copies if c.depot]
    juges = votants + [c for c in copies if not c.depot]

    if len({empreinte(c.foi) for c in juges}) == 1:
        # **Le verdict dit ce qu'il a mesuré, et pas plus.**
        #
        # Ce qui est comparé est le **publié** — c'est le bon choix entre dépôts,
        # puisque c'est lui que la personne suivante recevra. Mais « les N
        # exemplaires concordent » se lit comme « tout est aligné », et ce n'est
        # pas la même phrase : une copie peut porter sur son disque un travail
        # commité et non poussé, que le contrôle ne regarde pas.
        #
        # La phrase courte n'était pas fausse — elle répondait à une question
        # plus étroite que celle qu'on croit poser. Le tableau ci-dessus portait
        # déjà l'information, en `disque ≠ origin/…` ; il manquait qu'elle
        # survive jusqu'à la conclusion, seule ligne que beaucoup liront.
        en_cours = [c for c in copies if c.depot and c.publie is not None
                    and empreinte(c.publie) != empreinte(c.disque)]
        if not en_cours:
            print(f"\nLes {len(copies)} exemplaires concordent.")
            return 0
        print(f"\nLes {len(copies)} exemplaires **publiés** concordent.")
        print(
            f"Mais {len(en_cours)} porte{'nt' if len(en_cours) > 1 else ''} "
            f"sur le disque un travail qui n'est pas publié — le contrôle ne le"
        )
        print("compare pas, et il n'entre donc pas dans ce verdict :")
        for c in en_cours:
            sur = (git(c.dossier, "rev-parse", "--abbrev-ref", "HEAD") or "?").strip()
            print(f"     {c.nom:<22} sur {sur}")
        return 0

    if not votants:
        print("\nAucune copie versionnée — rien qui fasse autorité.")
        return 1

    # **Les dépôts d'abord.** Tant qu'ils ne s'accordent pas entre eux, il n'y a
    # pas de référence à retenir — et en nommer une quand même est déjà le
    # mensonge, parce que la ligne rendue a l'apparence d'un verdict.
    if len({empreinte(c.foi) for c in votants}) > 1:
        return divergence(votants)

    # Les dépôts concordent : leur contenu fait autorité, et l'écart restant est
    # celui de la racine. C'est le cas nominal, le seul où aligner a un sens.
    reference = votants[0]
    print("\nLes dépôts concordent. Seule la racine s'écarte.\n")
    for c in juges:
        if empreinte(c.foi) != empreinte(reference.foi):
            expliquer(reference, c)

    print(f"La racine s'aligne en dernier : --aligner-la-racine {reference.nom}")
    return 1


def main() -> int:
    base = racine()
    arguments = argparse.ArgumentParser(
        description="Éprouve que les quatre SYNCHRONISATION.md sont le même fichier."
    )
    arguments.add_argument(
        "--aligner-la-racine",
        metavar="DÉPÔT",
        help=f"recopie l'exemplaire publié d'un dépôt vers {base}/{FICHIER}",
    )
    options = arguments.parse_args()

    dossiers = exemplaires(base)
    if len(dossiers) < 2:
        print(f"Une seule copie sous {base} — rien à comparer.")
        return 0

    # **Un exemplaire qui disparaît pendant le relevé se nomme, il ne fait pas
    # tomber les autres.** Le 10 décembre 2026, un worktree démonté entre la
    # découverte et la lecture a levé `FileNotFoundError` et le relevé entier
    # s'est arrêté — alors que les autres copies étaient là, et lisibles. Les
    # sessions démontent leurs arbres à toute heure : la fenêtre n'est pas un
    # accident, c'est l'état normal d'une machine partagée. (PRO-274)
    copies: list[Copie] = []
    for d in dossiers:
        try:
            copies.append(Copie(d, base))
        except OSError as erreur:
            nom = str(d.relative_to(base)) if d != base else "racine"
            print(f"  ✗ {nom} a disparu pendant le relevé ({type(erreur).__name__}) — écarté, le reste est mesuré.")
    if len(copies) < 2:
        print(f"Moins de deux copies lisibles sous {base} — rien à comparer.")
        return 0

    # Un worktree n'est pas un exemplaire de plus : il partage l'autorité de son
    # arbre principal. Le laisser dans le décompte compterait deux fois le même
    # dépôt — et pourrait lui faire porter la référence depuis une branche en
    # cours. On le garde dans le tableau, pour dire ce qu'il montre à la session
    # qui l'occupe, mais il ne vote pas.
    vus: set[str] = set()
    for c in copies:
        c.vote = c.depot and c.depot_reel not in vus
        if c.depot:
            vus.add(c.depot_reel)

    if options.aligner_la_racine:
        voulue = options.aligner_la_racine
        source = next((c for c in copies if c.nom == voulue and c.vote), None)
        if source is None:
            connus = ", ".join(c.nom for c in copies if c.vote)
            print(f"✗  « {voulue} » n'est pas un dépôt lisible. Au choix : {connus}")
            return 1

        # **On refuse d'aligner tant que les dépôts ne s'accordent pas entre
        # eux.** Ce n'est pas une prudence, c'est un refus.
        #
        # Le décompte majoritaire est juste contre une racine périmée, et faux
        # pendant une **fenêtre de propagation** : le dépôt qui vient de
        # recevoir une entrée est minoritaire à un contre deux, et la majorité
        # est alors l'ancienne version. Le rapport désignait donc le retard
        # comme référence, et suggérait de figer la racine dessus.
        #
        # Il s'en expliquait en dessous, en listant qui porte quoi. Mais une
        # note qui annule une commande n'est lue que par ceux qui n'en avaient
        # pas besoin : le cas à couvrir est celui où l'on copie la ligne
        # suggérée sans descendre plus bas.
        #
        # La parade n'est donc pas un meilleur décompte — c'est un instrument
        # qui **refuse de répondre à une question qu'il ne peut pas trancher**.
        votants = [c for c in copies if c.vote]
        if len({empreinte(c.foi) for c in votants}) > 1:
            print("✗  Les dépôts ne concordent pas encore entre eux — rien n'est aligné.")
            print()
            for c in votants:
                print(f"     {c.nom:<22} {empreinte(c.foi)}  {len(c.foi.splitlines()):>4} lignes")
            print()
            print("   La racine s'aligne **en dernier**, sur un état déjà établi. Tant")
            print("   qu'ils diffèrent, aucun d'eux ne fait autorité : l'aligner sur")
            print("   l'un reviendrait à trancher entre eux par un vote, et c'est")
            print("   exactement ce que la majorité fait mal pendant une propagation.")
            print()
            print("   Porter ce qui manque dans chaque dépôt, puis relancer.")
            return 1
        (base / FICHIER).write_text(source.foi, encoding="utf-8")
        print(
            f"Racine alignée sur {source.nom} (origin/{source.branche}) — "
            f"{len(source.foi.splitlines())} lignes."
        )
        return 0

    return rapporter(copies)


if __name__ == "__main__":
    sys.exit(main())
