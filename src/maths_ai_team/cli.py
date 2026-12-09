"""Interface en ligne de commande : `python -m maths_ai_team <commande>`."""
from __future__ import annotations

import argparse
import sys

from . import agents_build, integrity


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


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="maths-ai-team", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verify-skill", help="vérifie l'intégrité du skill original").set_defaults(func=cmd_verify_skill)
    b = sub.add_parser("build-agents", help="génère .claude/agents/ depuis les fiches")
    b.add_argument("--check", action="store_true", help="vérifie sans écrire")
    b.set_defaults(func=cmd_build_agents)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
