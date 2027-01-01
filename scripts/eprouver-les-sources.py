#!/usr/bin/env python3
"""Éprouve `sources/` — la couche des textes en langue source.

    ./scripts/eprouver-les-sources.py

Rend **1** dès qu'un contrôle échoue, pour qu'un enchaînement s'arrête dessus.

## Pourquoi une épreuve, et pas seulement une relecture

Trois des contrôles ci-dessous portent sur des **licences**. Une licence qui
n'est tenue que par l'intention de celui qui écrit tient jusqu'à la première
session qui ne l'a pas lue.

Le plus important est le cloisonnement de **MorphGNT**. Ses étiquettes sont en
CC BY-SA — une clause de copyleft : ce qui s'y mélange en hérite. Elles vivent
donc dans le seul champ `mgnt`, et la couche fonctionnelle de l'ONT ne doit
jamais y entrer. Un schéma qui les fusionne ne se défusionne pas, et la clause
mordrait alors sur le travail de l'auteur.

C'est exactement le genre de contrainte qu'on croit tenir parce qu'on l'a
comprise. On la tient parce qu'une machine la mesure.
"""

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "sources"

# Les dossiers de `sources/` qui ne sont **pas** des témoins et qu'on ne
# déclare pas : le manifeste est le seul interrupteur, et ce qui n'y figure
# pas n'atteint jamais le lecteur.
# `translitterations` : tirée de he-wlc par scripts/translitterer-les-sources.py,
# ce n'est pas un témoin.
# `vis-a-vis` : pour un témoin sans versets, quel verset ONT fait face à quel
# bloc. C'est une table du vault, éprouvée plus bas contre le témoin qu'elle vise.
# `manuscripts` : où sont les photos des manuscrits. `grc-manuscripts` : leur texte
# grec, et `he-judean-desert` celui des rouleaux, rangés par manuscrit et non par livre ;
# éprouvés plus bas contre leur catalogue.
OUTILS = {"pont-septante", "translitterations", "vis-a-vis", "personnes", "fiches-grecques",
          "manuscripts", "grc-manuscripts", "he-judean-desert"}

# Ce qu'un mot a le droit de porter, par source. Un champ inattendu est une
# fuite : soit une donnée amont non déclarée, soit de la couche ONT qui
# descend dans un espace sous licence étrangère.
CHAMPS = {
    # `lettres` : la grande, petite ou suspendue lettre du codex, qui est une
    # marque de L et non une analyse d'OSHB — d'où sa place hors de l'îlot.
    # `apres` : le maqqef ou le paseq que le codex écrit après le mot.
    "he-wlc": ({"t", "oshb", "lettres", "apres"}, "oshb", {"seg", "lem", "morph", "id", "qere"}),
    "grc-sblgnt": ({"t", "mgnt"}, "mgnt", {"pos", "parse", "mot", "norm", "lem"}),
    "grc-byz": ({"t", "strong", "parse"}, None, set()),
    # Le guèze ne porte aucune morphologie : rien à cloisonner, mais la liste
    # reste fermée — un champ inattendu resterait une fuite.
    "gez-dillmann": ({"t"}, None, set()),
    "lat-vulgata": ({"t"}, None, set()),
    "syr-ocp": ({"t"}, None, set()),
    "grc-tischendorf": ({"t"}, None, set()),
    "arc-abegg": ({"t"}, None, set()),
    "lat-meyer": ({"t"}, None, set()),
    "cu-silvestre": ({"t"}, None, set()),
    "cu-volokolamsk": ({"t"}, None, set()),
}

FORMES_DE_LETTRE = {"grande", "petite", "suspendue"}
SIGNES_APRES = {"maqqef", "paseq"}
# Les mots français de la notation des manuscrits grecs (sources/README.md).
EDITORIAL_WORDS = re.compile(r"correcteur( \w+)?|la même main|1re main|perdu|blanc|rien|ou,")


def manuscript_complaints(folder: Path, licence: str, author: str, witness: str, foreign_sign: str) -> list[str]:
    """Chaque fichier dit ce que son catalogue annonce, dans la notation décrite au README."""
    key = folder.name
    catalog = json.loads((folder / "catalog.json").read_text(encoding="utf-8"))
    announced, present = catalog["manuscrits"], {path.stem for path in folder.glob("*.jsonl")}
    complaints = [f"{key} : {name} est au catalogue ou sur le disque, pas aux deux"
                  for name in sorted(announced.keys() ^ present)]
    if catalog.get("licence") != licence or author not in catalog.get("attribution", ""):
        complaints.append(f"{key} : licence ou attribution absente du catalogue")
    books = {path.stem for path in (folder.parent / witness).glob("*.jsonl") if "apparat" not in path.stem}
    for name in sorted(announced.keys() & present):
        rows = [json.loads(line) for line in (folder / f"{name}.jsonl").read_text(encoding="utf-8").splitlines()]
        references = [row["ref"] for row in rows]
        transcribed = sum("t" in row and "v" in row for row in rows)
        if len(references) != len(set(references)):
            complaints.append(f"{key}/{name} : un verset paraît deux fois")
        if transcribed != announced[name]["versets"]:
            complaints.append(f"{key}/{name} : {transcribed} versets, {announced[name]['versets']} au catalogue")
        for row in rows:
            if row["ref"].split(".")[0] not in books or ("t" in row) == ("omis" in row):
                complaints.append(f"{key}/{name} : ligne mal formée — {row['ref']}")
            elif re.search(foreign_sign, EDITORIAL_WORDS.sub("", row.get("t", ""))):
                complaints.append(f"{key}/{name} : signe étranger — {row['ref']} {row['t'][:80]}")
    return complaints


def main() -> int:
    plaintes = []

    def plainte(msg):
        plaintes.append(msg)

    if not SOURCES.is_dir():
        print("sources/ est absent.", file=sys.stderr)
        return 1

    manifeste = SOURCES / "MANIFEST.json"
    if not manifeste.is_file():
        print("sources/MANIFEST.json est absent.", file=sys.stderr)
        return 1
    doc = json.loads(manifeste.read_text(encoding="utf-8"))

    declarees = set(doc.get("sources", {}))
    sur_disque = {d.name for d in SOURCES.iterdir() if d.is_dir()}
    # **Nommer, plutôt qu'exempter.** Un dossier non déclaré est presque
    # toujours un oubli : la donnée est là, le manifeste l'ignore, le pipeline
    # n'émet rien, et rien ne le dit. Le contrôle doit donc rester dur.
    #
    # Mais un dossier peut être non déclaré **par décision** — c'est le cas du
    # pont, outil de travail que l'auteur a voulu invisible au lecteur le
    # 9 septembre 2026. Une liste d'exceptions vieillirait ; un nom tient. On
    # énumère donc ceux dont la non-déclaration est *l'intention*, et toute
    # autre absence reste une plainte.
    manquants = sur_disque - declarees - OUTILS
    fantomes = declarees - sur_disque
    if manquants or fantomes:
        plainte(f"le manifeste déclare {sorted(declarees)} ; "
                f"le disque porte {sorted(sur_disque)}")
    for outil in OUTILS & sur_disque:
        if outil in declarees:
            plainte(f"{outil} : déclaré au manifeste alors qu'il est un outil "
                    "de travail — il deviendrait visible au lecteur")

    for cle, meta in doc.get("sources", {}).items():
        # -- l'attribution voyage avec la source, jamais dans un écran à part --
        if not meta.get("attribution"):
            plainte(f"{cle} : pas d'attribution déclarée")
        for bloc in ("texte", "analyse"):
            if not (meta.get(bloc) or {}).get("licence"):
                plainte(f"{cle} : licence du {bloc} non déclarée")
        # Une source tirée d'un dépôt git doit dire lequel et à quel commit.
        # Une source tirée d'un site doit dire l'URL et la permission obtenue.
        if meta.get("depot_amont"):
            if meta.get("commit_amont") in (None, "", "inconnu"):
                plainte(f"{cle} : commit amont inconnu — import non rejouable")
        else:
            saisie = meta.get("saisie") or {}
            if not saisie.get("url"):
                plainte(f"{cle} : ni dépôt amont ni URL de saisie")
            if saisie.get("licence") and "non commercial" in saisie["licence"] \
               and not saisie.get("permission"):
                plainte(f"{cle} : saisie sous clause non commerciale sans "
                        f"permission déclarée")
        # Un témoin amputé doit le dire. Une lacune tue en silence : le texte
        # reste bien formé, il manque seulement un passage que personne ne
        # cherche. Si la source déclare une lacune, elle doit dire aussi ce
        # que sa numérotation en fait.
        if meta.get("lacune") and not meta.get("numerotation"):
            plainte(f"{cle} : une lacune est déclarée sans dire ce que la "
                    f"numérotation en fait — un renvoi peut tomber à côté")

        # ── L'apparat, quand la source en déclare un ──────────────────────
        #
        # Sans ce contrôle, ces fichiers ne seraient lus par personne : ils ne
        # figurent pas dans `livres`, donc la boucle principale les ignore. Un
        # fichier que rien ne vérifie est un fichier qui pourrit.
        if app := meta.get("apparat"):
            declarees = set(app.get("editions", []))
            if not declarees:
                plainte(f"{cle} : apparat déclaré sans liste d'éditions")
            for garde in ("avertissement", "licence"):
                if not app.get(garde):
                    plainte(f"{cle} : apparat sans {garde}")
            vues, entrees = set(), 0
            for f in sorted((SOURCES / cle).glob("*-apparat.jsonl")):
                for n, ligne in enumerate(
                    f.read_text(encoding="utf-8").splitlines(), 1
                ):
                    if not ligne.strip():
                        continue
                    try:
                        e = json.loads(ligne)
                    except json.JSONDecodeError as err:
                        plainte(f"{f.name}:{n} : JSON illisible — {err}")
                        break
                    entrees += 1
                    vues.update(e.get("editions", []))
                    vues.update(e.get("crochets", []))
                    for v in e.get("variantes", []):
                        vues.update(v.get("editions", []))
                        vues.update(v.get("crochets", []))
                        # Une variante sans aucune édition est le signe d'un
                        # sigle non reconnu par le lecteur amont — le défaut
                        # qui a produit 39 entrées muettes à la première passe.
                        if not v.get("editions") and not v.get("crochets"):
                            plainte(f"{f.name}:{n} : variante sans édition — "
                                    f"un sigle a échappé au découpage")
                    if any(c.isascii() and c.isalpha() for c in e.get("lecon", "")):
                        plainte(f"{f.name}:{n} : la leçon porte du latin — "
                                f"« {e['lecon'][:40]} » ; un sigle n'a pas été "
                                f"détaché")
            if entrees != app.get("entrees"):
                plainte(f"{cle} : apparat — {entrees} entrées sur le disque, "
                        f"{app.get('entrees')} au manifeste")
            if inconnues := vues - declarees:
                plainte(f"{cle} : apparat — éditions citées mais non déclarées "
                        f"au manifeste : {sorted(inconnues)}")

        attendus, ilot, champs_ilot = CHAMPS.get(cle, (None, None, set()))
        if attendus is None:
            plainte(f"{cle} : source inconnue de l'épreuve")
            continue

        # -- le cloisonnement du copyleft, mesuré et non supposé ---------------
        copyleft = (meta.get("analyse") or {}).get("copyleft")
        if copyleft and ilot is None:
            plainte(f"{cle} : analyse sous copyleft sans champ dédié")

        for livre, attendu in sorted(meta.get("livres", {}).items()):
            chemin = SOURCES / cle / f"{livre}.jsonl"
            if not chemin.is_file():
                plainte(f"{cle}/{livre}.jsonl : absent")
                continue
            versets = mots = 0
            vus = set()
            for n, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
                try:
                    v = json.loads(ligne)
                except json.JSONDecodeError as e:
                    plainte(f"{cle}/{livre}.jsonl:{n} : JSON illisible — {e}")
                    break
                ref = v.get("ref")
                if ref in vus:
                    plainte(f"{cle}/{livre}.jsonl:{n} : référence en double — {ref}")
                vus.add(ref)
                if ref != f"{livre}.{v.get('c')}.{v.get('v')}":
                    plainte(f"{cle}/{livre}.jsonl:{n} : `ref` désaccordé — {ref}")
                versets += 1
                for mot in v.get("w", []):
                    mots += 1
                    trop = set(mot) - attendus
                    if trop:
                        plainte(f"{cle}/{livre}.jsonl:{n} : champs non déclarés "
                                f"au niveau du mot — {sorted(trop)}")
                    if ilot and ilot in mot:
                        fuite = set(mot[ilot]) - champs_ilot
                        if fuite:
                            plainte(f"{cle}/{livre}.jsonl:{n} : `{ilot}` porte "
                                    f"{sorted(fuite)} — l'îlot sous licence "
                                    f"étrangère doit rester fermé")
                    if not mot.get("t"):
                        plainte(f"{cle}/{livre}.jsonl:{n} : mot sans texte")
                    if "apres" in mot and mot["apres"] not in SIGNES_APRES:
                        plainte(f"{cle}/{livre}.jsonl:{n} : `apres` vaut "
                                f"{mot['apres']!r} — attendu {sorted(SIGNES_APRES)}")
                    for lettre in mot.get("lettres", []):
                        debut, fin = lettre.get("debut"), lettre.get("fin")
                        if (lettre.get("forme") not in FORMES_DE_LETTRE
                                or not isinstance(debut, int)
                                or not isinstance(fin, int)
                                or not 0 <= debut < fin <= len(mot.get("t", ""))):
                            plainte(f"{cle}/{livre}.jsonl:{n} : lettre marquée "
                                    f"hors du mot ou de forme inconnue — {lettre}")
                if "nun_inverse" in v and v["nun_inverse"] is not True:
                    plainte(f"{cle}/{livre}.jsonl:{n} : `nun_inverse` vaut "
                            f"{v['nun_inverse']!r} ; il est présent et vrai, "
                            f"ou absent")
            if versets != attendu["versets"] or mots != attendu["mots"]:
                plainte(f"{cle}/{livre}.jsonl : {versets} versets / {mots} mots "
                        f"sur le disque, {attendu['versets']} / {attendu['mots']} "
                        f"au manifeste")

    # -- les tables de vis-à-vis : chaque valeur désigne un bloc du témoin ---
    for table in sorted((SOURCES / "vis-a-vis").glob("*/*.json")):
        cle = table.parent.name
        meta = doc["sources"].get(cle)
        if meta is None:
            plainte(f"vis-a-vis/{cle} : témoin absent du manifeste")
            continue
        livres = [l for l, m in meta.get("livres", {}).items() if m.get("slug") == table.stem]
        if len(livres) != 1:
            plainte(f"vis-a-vis/{cle}/{table.name} : aucun livre de {cle} n'a ce slug")
            continue
        blocs = {json.loads(l)["c"] for l in
                 (SOURCES / cle / f"{livres[0]}.jsonl").read_text(encoding="utf-8").splitlines()}
        for unite, valeurs in json.loads(table.read_text(encoding="utf-8")).items():
            if not unite.startswith(f"{table.stem}-"):
                plainte(f"vis-a-vis/{cle}/{table.name} : unité étrangère au livre — {unite}")
            for rang, valeur in enumerate(valeurs, 1):
                if valeur is not None and (not isinstance(valeur, str)
                                           or not valeur.isdigit()
                                           or int(valeur) not in blocs):
                    plainte(f"vis-a-vis/{cle}/{table.name} : {unite} ⁽{rang}⁾ → "
                            f"{valeur!r}, qui ne désigne aucun bloc du témoin")

    plaintes += manuscript_complaints(SOURCES / "grc-manuscripts", "CC BY 4.0", "INTF", "grc-sblgnt", r"[<>&a-zA-Z]")
    plaintes += manuscript_complaints(
        SOURCES / "he-judean-desert", "CC BY-NC 4.0", "Abegg", "he-wlc", r"[^א-ת\u05af \[\]…|‖▢⁽⁾⟨⟩⟦⟧]")

    for p in plaintes[:40]:
        print(p, file=sys.stderr)
    if len(plaintes) > 40:
        print(f"… et {len(plaintes) - 40} autres.", file=sys.stderr)

    if plaintes:
        print(f"\n{len(plaintes)} plainte(s).", file=sys.stderr)
        return 1

    t = {c: m["totaux"] for c, m in doc["sources"].items()}
    for c, v in t.items():
        print(f"{c:12} {v['livres']:3} livres  {v['versets']:6} versets  "
              f"{v['mots']:7} mots")
    print("\nsources/ : rien à redire.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
