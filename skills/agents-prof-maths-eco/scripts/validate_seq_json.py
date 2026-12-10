#!/usr/bin/env python3
"""Valide un JSON de séquence CreateDocMaths.

Usage : python3 -I validate_seq_json.py fichier.json
Sortie : liste d'ERREURS (bloquantes) et d'AVERTISSEMENTS. Code de sortie 1 s'il y a des erreurs.
"""
import json
import re
import sys

COMPETENCES = {"Chercher", "Modéliser", "Représenter", "Raisonner", "Calculer", "Communiquer"}
SEQ_STR = ["id", "nom", "niveau", "classe", "boRef", "bo", "capacites", "cadre", "reco"]
SEANCE_STR = ["id", "seq", "nom", "date", "objectifs", "prereq", "objFin", "travail", "statut"]
PHASE_STR = ["duree", "nom", "contenu", "comment", "mode", "support", "modalites"]
STATUTS = {"prete", "faite"}
TYPES = {"", "eval"}
MODES = {"a", "c"}


def as_int(v):
    try:
        return int(str(v).strip())
    except (ValueError, TypeError):
        return None


def main(path):
    errors, warnings, nombres = [], [], []
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
    except Exception as e:  # noqa: BLE001
        print(f"ERREUR : fichier illisible ({e})")
        return 1

    if not isinstance(d, dict) or "seqs" not in d or "seances" not in d:
        print("ERREUR : la racine doit contenir 'seqs' et 'seances'.")
        return 1
    seqs, seances = d["seqs"], d["seances"]
    if not isinstance(seqs, list) or len(seqs) < 1:
        errors.append("'seqs' doit être une liste non vide.")
        seqs = []
    if not isinstance(seances, list):
        errors.append("'seances' doit être une liste.")
        seances = []

    seq_ids = set()
    for i, s in enumerate(seqs):
        for k in SEQ_STR:
            if not isinstance(s.get(k), str) or not s.get(k).strip():
                errors.append(f"seqs[{i}].{k} manquant ou vide.")
        if "cov" in s and not isinstance(s["cov"], dict):
            errors.append(f"seqs[{i}].cov doit être un objet.")
        seq_ids.add(s.get("id"))
        for k in ("bo", "capacites"):
            lines = [l for l in str(s.get(k, "")).split("\n") if l.strip()]
            if lines and not all(l.lstrip().startswith("-") for l in lines):
                warnings.append(f"seqs[{i}].{k} : chaque ligne devrait commencer par « - ».")

    ids, numeros = set(), []
    for i, se in enumerate(seances):
        tag = f"seances[{i}] (n°{se.get('numero')})"
        for k in SEANCE_STR:
            if not isinstance(se.get(k), str) or not se.get(k).strip():
                (errors if k in ("id", "seq", "nom", "numero") else warnings).append(f"{tag}.{k} manquant ou vide.")
        if not isinstance(se.get("numero"), int):
            errors.append(f"{tag}.numero doit être un entier.")
        if se.get("id") in ids:
            errors.append(f"{tag}.id en double : {se.get('id')}.")
        ids.add(se.get("id"))
        numeros.append(se.get("numero"))
        if se.get("seq") not in seq_ids:
            errors.append(f"{tag}.seq ne correspond à aucune séquence.")
        if se.get("date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(se["date"])):
            errors.append(f"{tag}.date doit être AAAA-MM-JJ.")
        if se.get("statut") not in STATUTS:
            errors.append(f"{tag}.statut doit être parmi {sorted(STATUTS)}.")
        if se.get("type", "") not in TYPES:
            warnings.append(f"{tag}.type inhabituel : {se.get('type')!r}.")
        duree = as_int(se.get("duree"))
        if duree is None:
            errors.append(f"{tag}.duree doit être un nombre de minutes.")
        elif not isinstance(se.get("duree"), str):
            nombres.append(tag + ".duree")
        for k in ("comp", "compEval"):
            for c in se.get(k, []) or []:
                if c not in COMPETENCES:
                    errors.append(f"{tag}.{k} : compétence inconnue {c!r}.")
        if not se.get("comp"):
            warnings.append(f"{tag}.comp vide.")
        if se.get("type") == "eval" and not se.get("compEval"):
            warnings.append(f"{tag} est une évaluation sans compEval.")
        phases = se.get("phases")
        if not isinstance(phases, list) or not phases:
            errors.append(f"{tag}.phases doit être une liste non vide.")
        else:
            total, ok = 0, True
            for j, p in enumerate(phases):
                for k in PHASE_STR:
                    if k not in p:
                        errors.append(f"{tag}.phases[{j}].{k} manquant.")
                if p.get("mode") not in MODES:
                    warnings.append(f"{tag}.phases[{j}].mode inhabituel : {p.get('mode')!r}.")
                pd = as_int(p.get("duree"))
                if pd is None:
                    errors.append(f"{tag}.phases[{j}].duree non numérique.")
                    ok = False
                else:
                    total += pd
                    if not isinstance(p.get("duree"), str):
                        nombres.append(f"{tag}.phases[{j}].duree")
            if ok and duree is not None and total != duree:
                errors.append(f"{tag} : somme des phases = {total} min, duree = {duree} min.")
        if se.get("imgs"):
            size = sum(len(im.get("u", "")) for im in se["imgs"])
            if size > 200_000:
                warnings.append(f"{tag}.imgs : {size // 1000} ko d'images embarquées (fichier lourd).")

    if numeros and numeros != sorted(n for n in numeros if isinstance(n, int)):
        warnings.append("Les séances ne sont pas triées par numéro dans le fichier.")
    if len(set(numeros)) != len(numeros):
        errors.append("Numéros de séances en double.")
    if numeros:
        attendu = list(range(1, max(n for n in numeros if isinstance(n, int)) + 1))
        if sorted(numeros) != attendu:
            warnings.append(f"Numérotation non continue : {sorted(numeros)}.")
        for i, s in enumerate(seqs):
            m = re.search(r"(\d+)\s+séances", str(s.get("cadre", "")))
            if m and int(m.group(1)) != len(seances):
                warnings.append(f"seqs[{i}].cadre annonce {m.group(1)} séances, le fichier en contient {len(seances)}.")

    if nombres:
        warnings.append(f"{len(nombres)} durée(s) saisie(s) comme nombre au lieu d'une chaîne (ex. {nombres[0]}) ; normaliser en chaînes.")
    for e in errors:
        print("ERREUR :", e)
    for w in warnings:
        print("AVERTISSEMENT :", w)
    print(f"\n{len(errors)} erreur(s), {len(warnings)} avertissement(s) ; {len(seances)} séance(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
