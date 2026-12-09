"""Préparation de la connexion Google Drive MCP : validation de la configuration, sans secret.

Ce module ne se connecte à rien : il vérifie la STRUCTURE de la configuration et l'absence de secret
en clair. La connexion réelle ne peut être testée que depuis une session Claude Code où le serveur
MCP est configuré et autorisé (voir docs/DRIVE_MCP.md).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from .paths import ROOT

EXAMPLE = ROOT / "config" / "drive.example.json"
LOCAL = ROOT / "config" / "drive.local.json"
MCP_LOCAL = ROOT / ".mcp.json"
MCP_EXAMPLE = ROOT / ".mcp.json.example"

ID_RE = re.compile(r"^[A-Za-z0-9_-]{20,}$")
SECRET_KEY_RE = re.compile(r"(token|secret|password|passwd|api[_-]?key|private[_-]?key|client[_-]?secret|authorization)", re.I)
SECRET_VALUE_RE = re.compile(r"(ya29\.|AIza[0-9A-Za-z_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{20,}|GOCSPX-)")
ENV_REF_RE = re.compile(r"^\$\{[A-Z_][A-Z0-9_]*\}$")
ATTENDUS = ("maths", "ressources_officielles", "6eme", "5eme", "3eme", "1ere_tc", "modeles", "manuels_scolaires")


def load_config(path: Path | None = None) -> dict:
    p = path or (LOCAL if LOCAL.is_file() else EXAMPLE)
    return json.loads(p.read_text(encoding="utf-8"))


def validate_config(cfg: dict) -> list[str]:
    errs = []
    dossiers = cfg.get("dossiers", {})
    for k in ATTENDUS:
        v = dossiers.get(k)
        if not isinstance(v, str) or not ID_RE.match(v):
            errs.append(f"dossiers.{k} : identifiant Drive absent ou invalide")
    if cfg.get("regles", {}).get("originaux") != "lecture_seule":
        errs.append("regles.originaux doit valoir « lecture_seule »")
    errs += scan_for_secrets(cfg, "config")
    return errs


def scan_for_secrets(node, chemin: str = "") -> list[str]:
    """Signale toute clé « sensible » ou valeur ressemblant à un secret ; les références ${VAR} sont admises."""
    errs: list[str] = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k.startswith("_"):
                continue
            sub = f"{chemin}.{k}"
            if SECRET_KEY_RE.search(k) and k.lower() != "authorization" and not (isinstance(v, str) and ENV_REF_RE.match(v)):
                errs.append(f"{sub} : clé sensible, utiliser ${{VARIABLE}}")
            errs += scan_for_secrets(v, sub)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            errs += scan_for_secrets(v, f"{chemin}[{i}]")
    elif isinstance(node, str):
        if SECRET_VALUE_RE.search(node):
            errs.append(f"{chemin} : valeur ressemblant à un secret")
        if node.lower().startswith("bearer ") and not re.search(r"\$\{[A-Z_][A-Z0-9_]*\}", node):
            errs.append(f"{chemin} : jeton en clair, utiliser Bearer ${{VARIABLE}}")
    return errs


def validate_mcp(path: Path) -> list[str]:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    errs = scan_for_secrets({k: v for k, v in cfg.items()}, "mcp")
    servers = cfg.get("mcpServers", {})
    if "google-drive" not in servers:
        errs.append("serveur « google-drive » absent")
    else:
        url = servers["google-drive"].get("url", "")
        if "<" in url or not url.startswith("https://"):
            errs.append("url du serveur : à renseigner (https://…), le modèle contient encore un marqueur <…>")
    return errs
