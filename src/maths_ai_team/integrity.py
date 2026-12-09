"""Garantie de préservation du skill original.

Le manifeste `integrity/agents-prof-maths.sha256` est calculé à partir de l'archive
`agents-prof-maths.skill` (source de vérité). On vérifie que :
  1. le contenu de l'archive correspond au manifeste ;
  2. le dossier `skills/agents-prof-maths/` extrait est strictement identique.
"""
from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

from .paths import MANIFEST, SKILL_ARCHIVE, SKILL_DIR, SKILL_NAME


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def archive_hashes(archive: Path = SKILL_ARCHIVE) -> dict[str, str]:
    """{chemin relatif au dossier du skill: sha256} pour chaque fichier de l'archive."""
    out: dict[str, str] = {}
    with zipfile.ZipFile(archive) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            name = info.filename
            if name.startswith("/") or ".." in Path(name).parts:
                raise ValueError(f"Chemin suspect dans l'archive : {name}")
            prefix = f"{SKILL_NAME}/"
            if not name.startswith(prefix):
                raise ValueError(f"Fichier hors du dossier du skill : {name}")
            out[name[len(prefix):]] = _sha(z.read(info))
    return dict(sorted(out.items()))


def dir_hashes(directory: Path = SKILL_DIR) -> dict[str, str]:
    return {
        p.relative_to(directory).as_posix(): _sha(p.read_bytes())
        for p in sorted(directory.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
    }


def read_manifest(path: Path = MANIFEST) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split("  ", 1)
            out[rel] = digest
    return out


def write_manifest(path: Path = MANIFEST, archive: Path = SKILL_ARCHIVE) -> int:
    h = archive_hashes(archive)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{d}  {r}\n" for r, d in h.items()), encoding="utf-8")
    return len(h)


def compare(expected: dict[str, str], actual: dict[str, str]) -> list[str]:
    problems = []
    for rel in sorted(expected.keys() - actual.keys()):
        problems.append(f"manquant : {rel}")
    for rel in sorted(actual.keys() - expected.keys()):
        problems.append(f"en trop : {rel}")
    for rel in sorted(expected.keys() & actual.keys()):
        if expected[rel] != actual[rel]:
            problems.append(f"modifié : {rel}")
    return problems


def verify() -> list[str]:
    """Liste de problèmes (vide si tout est intact)."""
    manifest = read_manifest()
    problems = [f"archive {p}" for p in compare(manifest, archive_hashes())]
    problems += [f"dossier {p}" for p in compare(manifest, dir_hashes())]
    return problems
