#!/usr/bin/env python3
"""Vérifie qu'un document ne contient pas de notions hors programme.

Usage : python3 -I check_hors_programme.py <chapitre-id> <fichier.docx|.md|.txt|.json>
        chapitre-id : 6eme_divisions | 5eme_relatifs | 3eme_equations | 1ere_modelisation_quadratique
Code de sortie : 2 si une notion « explicite » est trouvée, 1 si « non_liste », 0 sinon.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references" / "programmes" / "hors_programme.json"


def lire_texte(chemin: Path) -> str:
    if chemin.suffix.lower() == ".docx":
        out = subprocess.run(["pandoc", str(chemin), "-t", "plain", "--wrap=none"],
                             capture_output=True, text=True, check=True)
        brut = subprocess.run(["pandoc", str(chemin), "-t", "markdown", "--wrap=none"],
                              capture_output=True, text=True, check=True)
        return out.stdout + "\n" + brut.stdout
    return chemin.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 64
    chap, fichier = sys.argv[1], Path(sys.argv[2])
    donnees = json.loads(REF.read_text(encoding="utf-8"))
    if chap not in donnees or chap.startswith("_"):
        print(f"Chapitre inconnu : {chap}. Connus : {[k for k in donnees if not k.startswith('_')]}")
        return 64
    texte = lire_texte(fichier)
    code = 0
    for severite, label, niveau in (("explicite", "HORS PROGRAMME", 2), ("non_liste", "NON LISTÉ", 1)):
        for regle in donnees[chap].get(severite, []):
            vus = set()
            for m in re.finditer(regle["motif"], texte, flags=re.IGNORECASE):
                debut = max(0, m.start() - 50)
                ctx = texte[debut:m.end() + 50].replace("\n", " ")
                if ctx in vus:
                    continue
                vus.add(ctx)
                print(f"[{label}] « {m.group(0)} » — {regle['raison']}\n    …{ctx}…")
                code = max(code, niveau)
    if code == 0:
        print("OK : aucune notion hors programme détectée (contrôle par mots-clés, ne remplace pas la relecture).")
    return code


if __name__ == "__main__":
    sys.exit(main())
