#!/usr/bin/env python3
"""Fabrique agents-prof-maths-eco.skill (archive zip) depuis skills/agents-prof-maths-eco/.

Usage : python3 -I tools/build_eco_skill.py
Le skill d'origine (agents-prof-maths.skill) n'est jamais touché.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "agents-prof-maths-eco"
SRC = ROOT / "skills" / NAME
OUT = ROOT / f"{NAME}.skill"


def fichiers():
    for p in sorted(SRC.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            yield p


def main():
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in fichiers():
            z.write(p, f"{NAME}/{p.relative_to(SRC).as_posix()}")
    print(f"{OUT.name} : {sum(1 for _ in fichiers())} fichiers")


if __name__ == "__main__":
    main()
