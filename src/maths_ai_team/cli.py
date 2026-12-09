"""Interface en ligne de commande : `python -m maths_ai_team <commande>`."""
from __future__ import annotations

import argparse
import sys

from . import agents_build, db, doctor, drive_config, integrity, mathcheck, orchestrator, validators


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


def cmd_drive_check(a: argparse.Namespace) -> int:
    errs = drive_config.validate_config(drive_config.load_config())
    print("Configuration des dossiers :", "OK" if not errs else "\n  - " + "\n  - ".join(errs))
    mcp = drive_config.MCP_LOCAL
    if mcp.is_file():
        e2 = drive_config.validate_mcp(mcp)
        print(".mcp.json :", "OK (structure)" if not e2 else "\n  - " + "\n  - ".join(e2))
        errs += e2
    else:
        print(".mcp.json : absent (normal tant que le serveur MCP n'est pas configuré ; voir docs/DRIVE_MCP.md)")
    print("Connexion Drive : NON TESTÉE ici (seule une session Claude Code avec le serveur MCP autorisé peut la tester).")
    return 1 if errs else 0


def cmd_mission(a: argparse.Namespace) -> int:
    con = db.connect(a.db)
    try:
        if a.action == "create":
            opts = [o for o in a.options.split(",") if o] if a.options is not None else None
            if a.sans_drive and opts is None:
                opts = []
            mid = orchestrator.create_mission(con, a.niveau, a.chapitre, a.chapitre_id, a.nb_seances, opts)
            print(mid)
        elif a.action == "list":
            for r in con.execute("SELECT id, statut FROM missions ORDER BY creee_le"):
                print(r["id"], r["statut"])
        elif a.action == "status":
            print(orchestrator.status_report(con, a.mission))
        elif a.action == "next":
            for r in orchestrator.ready_steps(con, a.mission):
                print(r["code"], "|", r["agent"] or r["kind"], "|", r["groupe"] or "-")
        elif a.action == "prompt":
            print(orchestrator.prompt_for(con, a.mission, a.step))
        elif a.action == "start":
            orchestrator.start_step(con, a.mission, a.step)
        elif a.action == "gate":
            res = orchestrator.run_gate(con, a.mission, a.step, a.file, a.accepter_non_liste)
            print(res.output)
            return 0 if res.ok or (res.code == 1 and a.accepter_non_liste and "NON LISTÉ" in res.output) else 1
        elif a.action == "done":
            orchestrator.finish_step(con, a.mission, a.step, a.output or [], a.note or "")
        return 0
    except orchestrator.MissionError as e:
        print(f"ERREUR : {e}", file=sys.stderr)
        return 2
    finally:
        con.close()


def cmd_memoire(a: argparse.Namespace) -> int:
    con = db.connect(a.db)
    if a.action == "set":
        db.memoire_set(con, a.cle, a.valeur, a.niveau, a.chapitre_id, a.source)
    else:
        v = db.memoire_get(con, a.cle, a.niveau, a.chapitre_id)
        print(v if v is not None else "")
        return 0 if v is not None else 1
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
    sub.add_parser("drive-check", help="valide la configuration Drive (sans connexion)").set_defaults(func=cmd_drive_check)
    m = sub.add_parser("mission", help="missions : create|list|status|next|prompt|start|gate|done")
    m.add_argument("action", choices=["create", "list", "status", "next", "prompt", "start", "gate", "done"])
    m.add_argument("mission", nargs="?")
    m.add_argument("step", nargs="?")
    m.add_argument("--db", default=None)
    m.add_argument("--niveau")
    m.add_argument("--chapitre")
    m.add_argument("--chapitre-id", dest="chapitre_id", choices=validators.CHAPITRES)
    m.add_argument("--nb-seances", dest="nb_seances", type=int)
    m.add_argument("--options", default=None, help="liste séparée par des virgules : " + ",".join(orchestrator.OPTIONS_POSSIBLES))
    m.add_argument("--sans-drive", action="store_true")
    m.add_argument("--file")
    m.add_argument("--output", action="append")
    m.add_argument("--note")
    m.add_argument("--accepter-non-liste", action="store_true", help="le professeur valide un avertissement « non listé »")
    m.set_defaults(func=cmd_mission)
    k = sub.add_parser("memoire", help="mémoire durable (choix du professeur, règles de style)")
    k.add_argument("action", choices=["set", "get"])
    k.add_argument("cle")
    k.add_argument("valeur", nargs="?", default="")
    k.add_argument("--niveau", default="")
    k.add_argument("--chapitre-id", dest="chapitre_id", default="")
    k.add_argument("--source", default="")
    k.add_argument("--db", default=None)
    k.set_defaults(func=cmd_memoire)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
