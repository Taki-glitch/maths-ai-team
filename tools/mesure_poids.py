#!/usr/bin/env python3
"""Mesure le poids estimé (en tokens) d'un skill et de parcours types.

Usage : python3 -I tools/mesure_poids.py <dossier_skill> [--detail]
Estimation : 1 token ~ 3,5 caractères en français (approximation, pas un décompte exact).
Les scripts .py ne sont comptés que s'ils sont LUS ; exécutés, ils ne coûtent que leur sortie.
"""
import sys
from pathlib import Path

CHARS_PAR_TOKEN = 3.5


def tok(p: Path) -> int:
    return int(len(p.read_text(encoding="utf-8")) / CHARS_PAR_TOKEN) if p.exists() else 0


def lire(skill: Path, rels):
    out = {}
    for r in rels:
        if "*" in r:
            for p in sorted(skill.glob(r)):
                out[str(p.relative_to(skill))] = tok(p)
        else:
            out[r] = tok(skill / r)
    return out


def main():
    skill = Path(sys.argv[1])
    detail = "--detail" in sys.argv
    print(f"== Skill : {skill}")
    total = 0
    for p in sorted(skill.rglob("*")):
        if p.is_file() and p.suffix in {".md", ".json", ".py", ".txt"}:
            t = tok(p)
            total += t
            if detail:
                print(f"{t:6d}  {p.relative_to(skill)}")
    print(f"{total:6d}  TOTAL (tout lu, cas pire théorique)\n")

    # Parcours : fichiers réellement lus selon la tâche (le routage fait la différence)
    base = ["SKILL.md", "references/livraison-drive.md"]  # la livraison Drive est lue à chaque tâche (absente de l'original : y est dans SKILL.md)
    parcours = {
        "Séquence complète 6ème (tous les agents)": base
        + ["references/niveaux.md", "references/fiche-chapitre.md", "references/style-prof.md",
           "references/charte-graphique.md", "references/json-createdocmaths.md",
           "references/bibliotheque-drive.md", "references/programmes/00-principes.md",
           "references/programmes/6eme_divisions.md", "references/agents/*.md"],
        "Un seul cours (agent Cours)": base
        + ["references/agents/04-cours.md", "references/style-prof.md",
           "references/programmes/6eme_divisions.md"],
        "Cahier de textes seul": base + ["references/agents/12-cahier-de-textes.md"],
        "Export JSON CreateDocMaths seul": base
        + ["references/agents/10-createdocmaths.md", "references/json-createdocmaths.md"],
    }
    if "Mode essentiel" in (skill / "SKILL.md").read_text(encoding="utf-8") or "**Essentiel**" in (skill / "SKILL.md").read_text(encoding="utf-8"):
        parcours["MODE ESSENTIEL : séquence 6ème (cours + exercices + évaluation)"] = base + [
            "references/niveaux.md", "references/style-prof.md", "references/charte-graphique.md",
            "references/agents/01-programme-bo.md", "references/agents/02-evaluation.md",
            "references/agents/04-cours.md", "references/agents/05-exercices.md",
            "references/agents/09-relecteur.md", "references/mode-essentiel.md",
            "references/programmes/00-principes.md", "references/programmes/6eme_divisions.md"]
    for nom, rels in parcours.items():
        d = lire(skill, rels)
        print(f"{sum(d.values()):6d}  {nom}")
        if detail:
            for k, v in sorted(d.items(), key=lambda x: -x[1])[:6]:
                print(f"          {v:5d} {k}")


if __name__ == "__main__":
    main()
