#!/usr/bin/env python3

"""Ce que le développement laisse derrière lui, mesuré puis rendu.

    ./scripts/recuperer-de-l-espace.py                     relève, ne touche à rien
    ./scripts/recuperer-de-l-espace.py --nettoyer          rend l'espace des postes sûrs
    ./scripts/recuperer-de-l-espace.py --nettoyer --tout   inclut ce qui coûte aux autres

## Pourquoi cet outil existe

Le 1er septembre 2026, le disque est tombé à **zéro octet** — au point que
Claude Code ne pouvait plus lancer une commande, l'outil devant écrire son
fichier de sortie avant d'exécuter. La veille, on était passé de 22 à 40 Go
libres ; une nuit a suffi à tout reprendre.

Ce n'était pas un ménage en retard. C'était une **fuite**, et elle a deux
sources que personne ne regardait :

**`CoreDevice/DeviceFS`** — un miroir de système de fichiers que Xcode tient par
appareil, qui grossit à **chaque installation d'app sur un simulateur**. Une
campagne de tests d'interface, qui réinstalle l'app à chaque cas mesuré, l'avait
porté à **89 Go** pour deux simulateurs. Personne ne le nomme jamais : on
soupçonne `DerivedData`, qui était vide.

**Et ce gisement-là n'existe plus — mesuré le 9 décembre 2026.** Sur macOS 27,
`CoreDevice/DeviceFS` n'est plus un dossier : c'est un **montage FSKit** adossé
au conteneur de `CoreDeviceService`, en lecture seule, ses miroirs portant le
flag `uchg`. Un `rm` y est refusé fichier par fichier et `df` ne bouge pas d'un
octet.

Pire : ce que `du` y compte n'appartient pas à ce chemin. Chaque
`device-*.localized` y expose **les données de l'appareil et le runtime iOS** —
`root/System`, `root/private` —, c'est-à-dire des octets qui vivent dans
`CoreSimulator/Devices` et dans les volumes de runtime, vus une seconde fois à
travers la vue. D'où un relevé qui dépasse le magasin qu'il prétend mesurer :
53,6 Go annoncés pour 36,0 Go de conteneurs réels.

Et ce relevé **bouge sans que personne ne touche à rien** : seul un simulateur
*allumé* expose son `root`. Éprouvé sur un cas dont on connaît la réponse — des
quatre miroirs, le seul qui porte un `root/` est le seul que `simctl list
devices booted` déclare allumé. Un chiffre qui dépend de ce qui tourne n'est pas
une taille.

Le raisonnement de septembre n'était pas faux ; **le système a bougé sous lui**.
Mais l'outil annonçait depuis un gisement qui ne rendrait rien, et il le
proposait *en premier*, `sur=True`. Comme `veiller-sur-l-espace.py` appelle
`--nettoyer` tout seul sous 5 Go — donc sans `--tout`, donc sur les postes sûrs
—, le filet automatique dépensait son effort sur un fantôme **au moment exact
de la crise**. Et sans crier : le garde-fou des fichiers protégés l'empêchait
d'échouer, si bien que l'outil annonçait puis ne rendait rien.

Le critère de détection est l'**écart de `st_dev`**, jamais la version du
système : un montage se reconnaît, une version se devine et se périme. Là où
`DeviceFS` est un montage, le script ne le parcourt plus et ne le propose
jamais, pas même avec `--tout`.

**Les `DerivedData` égarés dans `/tmp`** — sept dossiers de 3,4 Go, un par
session, aux noms inventés à la volée (`dd-vault`, `dd-test`, `dd-signe`…).
Chaque instance qui compile s'en crée un ; aucune ne le nettoie. Vingt-quatre
gigaoctets que rien dans le dépôt ne mentionne.

## Ce qu'il ne fait pas

Il **ne touche à rien qui ne se régénère pas**. Pas de `target/`, pas de
`.gradle`, pas de conteneur de simulateur : ceux-là coûtent une recompilation ou
un état de lecture, et c'est à un humain d'en décider. Ici, tout ce qui est
supprimé est un cache que l'outil qui l'a créé refabrique seul.

Et il **refuse de nettoyer pendant une compilation**. Vider un `DerivedData` que
`xcodebuild` tient ouvert ne casse rien de durable, mais fait échouer un travail
en cours chez quelqu'un d'autre — et sur cette machine, il y a toujours
quelqu'un d'autre.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

MAISON = Path.home()

# Les procédés qui, s'ils tournent, interdisent le nettoyage.
COMPILATEURS = ("xcodebuild", "swift-frontend", "cargo", "gradle", "rustc", "kotlin-compiler")


@dataclass
class Poste:
    """Un endroit qui accumule, et ce qu'il en coûte de le vider."""

    nom: str
    chemins: list[Path]
    cout: str
    #: Vrai si le contenu se refabrique tout seul, sans décision humaine.
    sur: bool = True
    #: Faux si l'outil ne doit **jamais** y toucher — ni avec `--nettoyer`, ni
    #: avec `--tout`. Un tel poste est mesuré et nommé, et son coût dit le geste
    #: humain qui le rendrait. Il existe parce que les deux états précédents ne
    #: couvraient pas le cas d'un endroit dont on veut **connaître** la taille
    #: sans qu'aucun drapeau n'autorise à l'effacer : `sur=False` promettait
    #: encore `--tout`, et `--tout` se lance en crise, c'est-à-dire au pire
    #: moment pour découvrir qu'on ne voulait pas de ce poste-là.
    rendable: bool = True

    def taille(self) -> int:
        return sum(_poids(c) for c in self.chemins if c.exists())


def _poids(chemin: Path) -> int:
    """La taille réelle sur le disque, en octets.

    On additionne les blocs alloués (`st_blocks`) et non `st_size` : APFS clone
    des fichiers entre le conteneur d'un simulateur et son miroir `CoreDevice`,
    et compter la taille apparente promettrait un espace que la suppression ne
    rendrait pas. C'est la différence entre annoncer 89 Go et en libérer 42.
    """
    total = 0
    for racine, _, fichiers in os.walk(chemin, onerror=lambda _: None):
        for f in fichiers:
            try:
                total += Path(racine, f).lstat().st_blocks * 512
            except OSError:
                pass
    return total


def _monte(chemin: Path) -> bool:
    """Vrai si ce chemin est un point de montage — mesuré, non deviné.

    Le critère est l'écart de `st_dev` avec le parent : deux inodes d'un même
    système de fichiers partagent ce numéro, un montage le change. C'est ce qui
    sépare un **dossier** d'une **vue** sur un magasin qui vit ailleurs — et
    sur cette machine l'écart est franc, 805306372 contre 16777229.

    On ne regarde pas la version de macOS, délibérément. Une version se devine,
    se périme, et il faut y repenser à chaque mise à jour ; un montage se
    reconnaît, et la reconnaissance restera vraie le jour où Apple changera
    encore d'avis — dans un sens comme dans l'autre.
    """
    try:
        return chemin.stat().st_dev != chemin.parent.stat().st_dev
    except OSError:
        return False


def note_des_miroirs(dev: Path) -> str | None:
    """Ce qu'il faut dire quand `DeviceFS` est une vue et non un gisement.

    Rendre `None` quand il n'y a rien à signaler : le dossier est absent, ou
    c'est un vrai dossier et les postes ci-dessous s'en occupent.
    """
    miroirs = dev / "CoreDevice/DeviceFS"
    if not miroirs.exists() or not _monte(miroirs):
        return None
    return (
        "  CoreDevice/DeviceFS est un montage FSKit, pas un dossier.\n"
        "  Il n'a aucun octet à lui : ce que `du` y compte est les données\n"
        "  des appareils et le runtime iOS, vus une seconde fois à travers\n"
        "  la vue — et seul un simulateur allumé expose les siennes, donc le\n"
        "  total bougerait sans que personne ne touche à rien.\n"
        "  Rien à y supprimer — ses miroirs sont en lecture seule, flag uchg.\n"
        "  Les octets des conteneurs sont comptés ci-dessous, une seule fois.\n"
    )


def _miroirs(dev: Path) -> tuple[list[Path], list[Path]]:
    """Les miroirs CoreDevice, séparés : simulateurs d'un côté, appareils de l'autre.

    Ils ne coûtent pas la même chose. Le miroir d'un simulateur se refait seul
    à la prochaine installation d'app ; celui d'un appareil physique se
    reconstruit par une **resynchronisation complète** au prochain branchement
    — des minutes, câble branché, au moment précis où l'on voulait déboguer.

    La date de modification ne les sépare pas : un simulateur est touché à
    chaque compilation, un appareil physique seulement quand on le branche —
    trier par ancienneté épargnerait le miroir qui ne coûte rien. Le disque,
    lui, tranche : un simulateur existe comme dossier sous
    `CoreSimulator/Devices`, un appareil physique n'y paraît jamais. Éprouvé
    sur un cas dont on connaît la réponse : les trois simulateurs que
    `simctl list` nomme classent tous « simulateur ».

    Le critère a un cas limite, et il est du bon côté : le miroir d'un
    simulateur *supprimé* de CoreSimulator n'a plus de dossier là-bas, donc il
    classe « appareil » et reste épargné — quelques gigaoctets gardés en trop.
    La faute inverse — supprimer un appareil physique — coûterait la
    resynchronisation. L'outil efface : il doit échouer vers la prudence.
    Ce n'est pas un défaut à corriger.
    """
    miroirs = dev / "CoreDevice/DeviceFS"
    # **Une vue n'est pas un gisement.** Quand `DeviceFS` est monté, il n'y a
    # ni octet à lui ni rien à y supprimer : on ne rend aucun poste, et
    # `note_des_miroirs` le dit en clair. Ne pas le parcourir n'est pas qu'une
    # précaution — `_poids` marcherait sur des dizaines de gigaoctets d'inodes
    # pour rendre un chiffre qui compte des blocs appartenant à autrui, et qui
    # varie selon les simulateurs allumés.
    if _monte(miroirs):
        return [], []

    simulateurs = dev / "CoreSimulator/Devices"
    sims: list[Path] = []
    physiques: list[Path] = []
    for miroir in sorted((dev / "CoreDevice/DeviceFS").glob("device-*")):
        udid = miroir.name.removeprefix("device-").removesuffix(".localized")
        (sims if (simulateurs / udid).is_dir() else physiques).append(miroir)
    return sims, physiques


def postes() -> list[Poste]:
    dev = MAISON / "Library/Developer"
    sims, physiques = _miroirs(dev)
    return [
        Poste(
            "CoreDevice — miroirs des simulateurs",
            sims,
            "rien : Xcode le refait à la prochaine installation",
        ),
        Poste(
            "CoreDevice — miroirs des appareils physiques",
            physiques,
            "une resynchronisation complète au prochain branchement de l'appareil",
            sur=False,
        ),
        # **Le magasin réel, celui que la vue montrait en double.** Il est
        # réel, lui : 36,0 Go mesurés le 9 décembre 2026. Mais il n'est pas
        # rendable, et c'est le principe même du module — « pas de conteneur de
        # simulateur : ceux-là coûtent une recompilation ou un état de lecture,
        # et c'est à un humain d'en décider ». Un `rm` dessus laisserait en
        # outre CoreSimulator avec des appareils qu'il croit encore avoir.
        #
        # Il est nommé plutôt que passé sous silence parce que c'est la seule
        # façon d'empêcher la faute que l'ancien poste provoquait : chercher
        # au mauvais endroit. On dit où sont les octets, et par quel geste.
        Poste(
            "Conteneurs des simulateurs",
            [dev / "CoreSimulator/Devices"],
            "xcrun simctl delete unavailable, puis simctl erase sur ceux qu'on garde",
            sur=False,
            rendable=False,
        ),
        Poste(
            "DerivedData égarés dans /tmp",
            sorted(Path("/private/tmp").glob("dd-*"))
            + sorted(Path("/private/tmp").glob("ont-*-dd")),
            "une recompilation à la session qui l'employait",
        ),
        # `Xcode/DerivedData`, et non `DerivedData` : seul le premier existe.
        # Le poste mesurait un dossier absent — treize gigaoctets relevés zéro,
        # sans un message. Et `sur=False` vient avec la correction : mesurer
        # juste rendait le poste dangereux, c'est le DerivedData vivant de
        # toutes les sessions iOS.
        Poste(
            "DerivedData d'Xcode",
            [dev / "Xcode/DerivedData"],
            "une recompilation complète à chaque session iOS",
            sur=False,
        ),
        # Même famille de coût que les miroirs d'appareils physiques, même
        # traitement — décision de l'auteur du 7 septembre 2026 : ce qui fait
        # attendre au prochain branchement s'épargne par défaut, `--tout` le
        # reprend en crise.
        Poste(
            "Symboles d'appareils physiques",
            list((dev / "Xcode/iOS DeviceSupport").glob("*")),
            "quelques minutes au prochain branchement d'un iPhone",
            sur=False,
        ),
        Poste(
            "Archives d'Xcode",
            list((dev / "Xcode/Archives").glob("*")),
            "rien : les builds sont chez Apple, les dSYM se retéléchargent",
        ),
    ]


def compile_en_ce_moment() -> list[str]:
    """Les compilations en cours, par leur nom de procédé."""
    vus: list[str] = []
    for nom in COMPILATEURS:
        r = subprocess.run(["pgrep", "-x", nom], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            vus.append(nom)
    return vus


def libre() -> int:
    s = os.statvfs("/")
    return s.f_bavail * s.f_frsize


def humain(octets: int) -> str:
    for unite in ("o", "Ko", "Mo", "Go"):
        if abs(octets) < 1024 or unite == "Go":
            return f"{octets:.1f} {unite}" if unite != "o" else f"{octets} o"
        octets /= 1024.0
    return f"{octets:.1f} Go"


def main() -> int:
    parseur = argparse.ArgumentParser(description=__doc__)
    parseur.add_argument(
        "--nettoyer",
        action="store_true",
        help="rendre l'espace des postes sûrs, au lieu de seulement le relever",
    )
    parseur.add_argument(
        "--tout",
        action="store_true",
        help="inclure les postes qui coûtent une recompilation ou une "
        "resynchronisation aux autres sessions",
    )
    args = parseur.parse_args()

    print(f"\n  Libre au départ : {humain(libre())}\n")

    note = note_des_miroirs(MAISON / "Library/Developer")
    if note:
        print(note)

    liste = postes()
    total = 0
    differe = 0
    for p in liste:
        t = p.taille()
        # **Un poste non rendable ne compte dans aucun total.** L'additionner
        # promettrait un espace qu'aucun drapeau ne rendra — c'est exactement
        # la faute que les miroirs `CoreDevice` commettaient. Il est nommé,
        # mesuré, et son coût dit le geste humain : c'est tout son office.
        if not p.rendable:
            if t:
                print(f"  {humain(t):>10}   {p.nom}   — relevé seulement")
                print(f"               se rend par : {p.cout}")
            continue
        total += t
        if not p.sur:
            differe += t
        if t == 0:
            continue
        retenue = "" if p.sur or args.tout else "   — épargné sans --tout"
        print(f"  {humain(t):>10}   {p.nom}{retenue}")
        print(f"               coûte : {p.cout}")

    if total == 0:
        print("  Rien à rendre — les caches connus sont déjà vides.\n")
        return 0

    # Deux chiffres, parce qu'ils ne promettent pas la même chose : le relevé
    # complet, et ce que `--nettoyer` rendra vraiment. Annoncer le premier pour
    # le second, c'est promettre un espace que la suppression ne rendra pas —
    # le défaut exact que `_poids` corrige déjà pour les blocs APFS.
    vise = total if args.tout else total - differe
    if vise != total:
        print(f"\n  {humain(total):>10}   au total, dont {humain(vise)} que --nettoyer rendrait\n")
    else:
        print(f"\n  {humain(total):>10}   au total\n")

    if not args.nettoyer:
        print("  Relevé seulement. Ajouter --nettoyer pour rendre l'espace.\n")
        return 0

    if vise == 0:
        print("  Rien à rendre sans --tout — chaque poste restant coûte à une session.\n")
        return 0

    # **Refuser plutôt que casser le travail d'un autre.**
    #
    # Cette machine porte plusieurs sessions à la fois. Vider un `DerivedData`
    # qu'`xcodebuild` tient ouvert fait échouer une compilation en cours chez
    # quelqu'un qui n'a rien demandé. On préfère ne rien faire et le dire.
    occupes = compile_en_ce_moment()
    if occupes:
        print(f"  ✗ Une compilation tourne ({', '.join(occupes)}) — rien n'est nettoyé.")
        print("    Attendre qu'elle finisse, ou prévenir la session concernée.\n")
        return 1

    avant = libre()
    for p in liste:
        # `rendable=False` tient **même sous `--tout`** : c'est sa raison
        # d'être, et `--tout` se lance en crise — au pire moment pour
        # découvrir qu'on ne voulait pas de ce poste-là.
        if not p.rendable:
            continue
        if not p.sur and not args.tout:
            continue
        for c in p.chemins:
            if not c.exists():
                continue
            # **Un fichier protégé ne doit pas faire abandonner le dossier.**
            #
            # `CoreDevice` contient des liens que le système refuse de suivre —
            # `DiagnosticReports` en est un. Sans ce garde-fou, une seule
            # exception faisait renoncer aux gigaoctets qui suivaient, et
            # l'outil rendait « 78 Mo » là où il en promettait 2,6.
            refuses: list[str] = []

            def sauter(_fn, chemin, _exc, _refuses=refuses):
                _refuses.append(chemin)

            try:
                if c.is_dir() and not c.is_symlink():
                    shutil.rmtree(c, onerror=sauter)
                else:
                    c.unlink()
            except OSError as e:
                print(f"  ✗ {c} : {e}")
            if refuses:
                print(f"     ({len(refuses)} élément(s) protégé(s) laissés dans {c.name})")

    rendu = libre() - avant
    print(f"  Libre à l'arrivée : {humain(libre())}   (+{humain(rendu)})\n")

    # L'écart entre le relevé et le rendu n'est pas une erreur : APFS partage
    # des blocs entre fichiers clonés, et un même bloc compté deux fois ne se
    # libère qu'une. On le dit plutôt que de laisser croire à un défaut.
    if rendu < vise * 0.9:
        print(f"  Note : {humain(vise)} visés, {humain(rendu)} rendus.")
        print("  APFS partage des blocs entre fichiers clonés — l'écart est normal.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
