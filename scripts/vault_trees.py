"""Où vivent les textes du vault, avant et après leur déménagement sous `corpus/`.

Les deux rangements sont lus ensemble : les scripts passent d'abord, les dossiers
ensuite. Un arbre absent ne donne aucun fichier.
"""

LOCKED = ("locked", "corpus/locked")
DRAFTS = ("brouillons", "drafts", "corpus/brouillons", "corpus/drafts")
IN_WRITING = ("in-writing", "corpus/in-writing")


def is_under(relative_path, trees):
    return str(relative_path).startswith(tuple(f"{tree}/" for tree in trees))
