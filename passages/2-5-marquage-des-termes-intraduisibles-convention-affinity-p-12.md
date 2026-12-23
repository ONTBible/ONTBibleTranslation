# 2.5 Marquage des termes intraduisibles — convention Affinity Publisher

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.5 Marquage des termes intraduisibles — convention Affinity Publisher », partie 12. Empreinte de la section : `121a7d2650b638c4`. Régénérer : `python3 knowledge/decouper.py`.*

**Une exception, et elle est le vrai périmètre.** Ce qui compte n'est pas le
fichier, c'est ==ce qui fabrique un lemme==. Les entrées de glossaire de ce
document sont lues par le pipeline et émises vers `dist/` : un gras d'insistance
posé ==à l'intérieur d'une entrée== y devient un terme émis, donc un mot d'or
sans fiche. Dix-neuf l'ont été et ont été convertis le 25 août 2026 — c'est le
seul endroit de ce fichier où la règle mord, et elle y mord entièrement.

==Mesuré, et non déduit.== Deux témoins plantés le 8 septembre 2026, un dans une
puce du §2.5 et un dans une case du §3, puis une construction :

- celui du §2.5 ==est devenu un lemme==. La puce d'un terme devient sa note de
  balisage dans `glossary.json`, et cette note est découpée en nœuds : le gras y
  ressort en nœud `term`, avec son propre `lemma`, et le rapport l'a signalé en
  lien mort ;
- celui du §3 ==n'a rien produit==. Le §2.5 a la préséance sur le §3 pour la
  définition (`reference.rs`), et le terme témoin avait déjà sa puce : sa case du
  §3 n'était pas lue.

Le §3 mord donc lui aussi, mais ==seulement pour les termes qui n'ont pas de
puce au §2.5== — ceux dont il fournit la définition. La prudence est de traiter
les deux, ce que la passe du 25 août avait fait.

**Pourquoi il fallait l'écrire.** Le document portait 337 gras d'insistance, et
==la phrase qui interdit le gras d'insistance en emploie trois==, dont un sur le
mot « accentuation », dans la clause même qui renvoie à `==…==`. Une règle que
son propre porteur viole à chaque page n'est pas violée : elle a ==un périmètre
que personne n'a écrit==. C'est exactement la forme du §2.9 — une pratique non
écrite ne se compare à rien, donc elle ne peut pas diverger visiblement. Elle est
écrite maintenant.
