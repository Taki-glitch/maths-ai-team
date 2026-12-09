"""Diagnostic de l'environnement : n'affirme « OK » que ce qui est réellement vérifié."""
from __future__ import annotations

import importlib
import shutil
import subprocess
import sys
from dataclasses import dataclass

from . import agents_build, integrity
from .paths import SCRIPTS_DIR


@dataclass
class Check:
    name: str
    ok: bool
    detail: str


def run_checks() -> list[Check]:
    out: list[Check] = []
    v = sys.version_info
    out.append(Check("Python >= 3.10", v >= (3, 10), f"{v.major}.{v.minor}.{v.micro}"))
    for mod in ("sympy", "docx", "yaml"):
        try:
            m = importlib.import_module(mod)
            out.append(Check(f"module {mod}", True, getattr(m, "__version__", "présent")))
        except ImportError as e:
            out.append(Check(f"module {mod}", False, str(e)))
    pandoc = shutil.which("pandoc")
    if pandoc:
        ver = subprocess.run([pandoc, "--version"], capture_output=True, text=True).stdout.splitlines()[0]
        out.append(Check("pandoc (Word + contrôle .docx)", True, ver))
    else:
        out.append(Check("pandoc (Word + contrôle .docx)", False, "absent : requis par md_to_docx.py et check_hors_programme.py (.docx)"))
    for s in ("validate_seq_json.py", "check_hors_programme.py", "md_to_docx.py", "build_reference_docx.py"):
        out.append(Check(f"script {s}", (SCRIPTS_DIR / s).is_file(), "présent"))
    problems = integrity.verify()
    out.append(Check("skill original intact", not problems, "32 fichiers conformes" if not problems else "; ".join(problems[:3])))
    stale = agents_build.check_up_to_date()
    out.append(Check("15 agents à jour", not stale, "synchronisés" if not stale else "; ".join(stale[:3])))
    return out
