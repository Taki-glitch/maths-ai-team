"""Appels aux scripts de validation ORIGINAUX du skill (jamais réimplémentés ici).

Chaque script est lancé tel quel avec `python3 -I` (mode isolé, comme le prescrit SKILL.md).
"""
from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from .paths import SCRIPTS_DIR, SKILL_DIR

CHAPITRES = ("6eme_divisions", "5eme_relatifs", "3eme_equations", "1ere_modelisation_quadratique")


@dataclass
class Result:
    code: int
    output: str

    @property
    def ok(self) -> bool:
        return self.code == 0


def _run(script: str, *args: str | Path) -> Result:
    cmd = [sys.executable, "-I", str(SCRIPTS_DIR / script), *map(str, args)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return Result(p.returncode, (p.stdout + p.stderr).strip())


def validate_seq_json(path: str | Path) -> Result:
    """validate_seq_json.py : 0 = aucune erreur (des avertissements restent possibles)."""
    return _run("validate_seq_json.py", Path(path).resolve())


def check_hors_programme(chapitre: str, path: str | Path) -> Result:
    """check_hors_programme.py : 0 = rien, 1 = « non listé », 2 = hors programme explicite, 64 = usage."""
    return _run("check_hors_programme.py", chapitre, Path(path).resolve())


def md_to_docx(entree: str | Path, sortie: str | Path, niveau: str = "", chapitre: str = "",
               entete_eleve: bool = False) -> Result:
    args: list[str | Path] = [Path(entree).resolve(), Path(sortie).resolve()]
    if niveau:
        args += ["--niveau", niveau]
    if chapitre:
        args += ["--chapitre", chapitre]
    if entete_eleve:
        args.append("--entete-eleve")
    return _run("md_to_docx.py", *args)


def reference_docx() -> Path:
    return SKILL_DIR / "assets" / "reference.docx"
