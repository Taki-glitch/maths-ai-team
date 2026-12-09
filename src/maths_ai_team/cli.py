"""Interface en ligne de commande : `python -m maths_ai_team <commande>`."""
from __future__ import annotations

import argparse
import sys

from . import agents_build, doctor, integrity, mathcheck, validators


def cmd_verify_skill(_: argparse.Namespace) -> int:
    problems = integrity.verify()
    if problems:
        print("Skill ALTÉRÉ :")
        for p in problems:
            print("  -", p)
        return 1
    print(f"OK : skill original intact ({len(integrity.read_manifest())} fichiers).")
    return 0


def cmd_build_agents(args: argparse.Namespace) -> int:
    if args.check:
        problems = agents_build.check_up_to_date()
        for p in problems:
            print(p)
        print("OK : agents à jour." if not problems else "Agents à régénérer.")
        return 1 if problems else 0
    written = agents_build.build_all()
    print(f"{len(written)} agents écrits dans .claude/agents/")
    return 0


def cmd_doctor(_: argparse.Namespace) -> int:
    checks = doctor.run_checks()
    for c in checks:
        print(f"[{'OK' if c.ok else 'ÉCHEC'}] {c.name} : {c.detail}")
    return 0 if all(c.ok for c in checks) else 1


def _show(res: validators.Result) -> int:
    print(res.output)
    return res.code


def cmd_validate_json(a: argparse.Namespace) -> int:
    return _show(validators.validate_seq_json(a.fichier))


def cmd_check_programme(a: argparse.Namespace) -> int:
    return _show(validators.check_hors_programme(a.chapitre, a.fichier))


def cmd_to_docx(a: argparse.Namespace) -> int:
    return _show(validators.md_to_docx(a.entree, a.sortie, a.niveau, a.chapitre, a.entete_eleve))


def cmd_sympy(a: argparse.Namespace) -> int:
    if a.mode == "egal":
        ok = mathcheck.same_value(a.a, a.b)
        print("égales" if ok else "DIFFÉRENTES")
        return 0 if ok else 1
    print(mathcheck.solve(a.a))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="maths-ai-team", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verify-skill", help="vérifie l'intégrité du skill original").set_defaults(func=cmd_verify_skill)
    b = sub.add_parser("build-agents", help="génère .claude/agents/ depuis les fiches")
    b.add_argument("--check", action="store_true", help="vérifie sans écrire")
    b.set_defaults(func=cmd_build_agents)
    sub.add_parser("doctor", help="diagnostic de l'environnement").set_defaults(func=cmd_doctor)
    v = sub.add_parser("validate-json", help="valide un JSON CreateDocMaths (script original)")
    v.add_argument("fichier")
    v.set_defaults(func=cmd_validate_json)
    c = sub.add_parser("check-programme", help="contrôle hors programme (script original)")
    c.add_argument("chapitre", choices=validators.CHAPITRES)
    c.add_argument("fichier")
    c.set_defaults(func=cmd_check_programme)
    d = sub.add_parser("to-docx", help="Markdown -> Word avec la charte (script original)")
    d.add_argument("entree")
    d.add_argument("sortie")
    d.add_argument("--niveau", default="")
    d.add_argument("--chapitre", default="")
    d.add_argument("--entete-eleve", action="store_true")
    d.set_defaults(func=cmd_to_docx)
    y = sub.add_parser("sympy", help="contrôle SymPy : `egal A B` ou `resoudre 'eq'`")
    y.add_argument("mode", choices=["egal", "resoudre"])
    y.add_argument("a")
    y.add_argument("b", nargs="?")
    y.set_defaults(func=cmd_sympy)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
