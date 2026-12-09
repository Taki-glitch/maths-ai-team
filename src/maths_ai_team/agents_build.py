"""Génère les sous-agents Claude Code (.claude/agents/) à partir des 14 fiches du skill.

Principe : le texte de chaque fiche est repris **tel quel** (aucune reformulation).
Seuls sont ajoutés un en-tête YAML (nom, description tirée de la section « Mission » de la fiche,
outils) et un court paragraphe indiquant la racine du skill pour résoudre les chemins relatifs.
Le directeur pédagogique n'a pas de fiche d'origine : son texte est écrit à la main dans
`src/maths_ai_team/director.md` à partir de SKILL.md.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from .paths import AGENTS_OUT, AGENTS_SRC, ROOT, SKILL_DIR

TOOLS_PRODUCTION = ["Read", "Write", "Edit", "Bash", "Glob", "Grep"]
TOOLS_LECTURE = ["Read", "Bash", "Glob", "Grep"]  # le relecteur ne modifie rien


@dataclass(frozen=True)
class AgentSpec:
    numero: str
    slug: str
    tools: list[str] | None  # None = hérite de tous les outils (dont MCP Drive)


SPECS: list[AgentSpec] = [
    AgentSpec("01", "programme-bo", TOOLS_PRODUCTION),
    AgentSpec("02", "evaluation", TOOLS_PRODUCTION),
    AgentSpec("03", "decouverte", TOOLS_PRODUCTION),
    AgentSpec("04", "cours", TOOLS_PRODUCTION),
    AgentSpec("05", "exercices", TOOLS_PRODUCTION),
    AgentSpec("06", "questions-flash", TOOLS_PRODUCTION),
    AgentSpec("07", "tache-complexe", TOOLS_PRODUCTION),
    AgentSpec("08", "figures", TOOLS_PRODUCTION),
    AgentSpec("09", "relecteur", TOOLS_LECTURE),
    AgentSpec("10", "createdocmaths", TOOLS_PRODUCTION),
    AgentSpec("11", "cahier-modele", TOOLS_PRODUCTION),
    AgentSpec("12", "cahier-de-textes", TOOLS_PRODUCTION),
    AgentSpec("13", "bibliotheque", None),  # a besoin du connecteur Drive
    AgentSpec("14", "feuille-de-route", None),  # idem
]

PREFIX = "maths-"
DIRECTOR_SLUG = "directeur-pedagogique"
DIRECTOR_SRC = Path(__file__).with_name("director.md")

PREAMBLE = (
    "> **Racine du skill : `skills/agents-prof-maths/`.** Les chemins `references/...` et `scripts/...` "
    "de la fiche ci-dessous s'entendent à partir de cette racine. Les règles transversales sont dans "
    "`skills/agents-prof-maths/SKILL.md`. Réponds en français. Les documents originaux du professeur "
    "sont en lecture seule.\n\n"
)


def fiche_path(spec: AgentSpec) -> Path:
    matches = sorted(AGENTS_SRC.glob(f"{spec.numero}-*.md"))
    if len(matches) != 1:
        raise FileNotFoundError(f"Fiche {spec.numero} introuvable ou ambiguë dans {AGENTS_SRC}")
    return matches[0]


def mission_text(fiche: str) -> str:
    """Texte de la section « ## Mission » (première ligne non vide), pour la description."""
    m = re.search(r"^## Mission\s*\n(.+?)(?:\n\s*\n|\n## )", fiche, flags=re.S | re.M)
    if not m:
        raise ValueError("Section « Mission » absente de la fiche")
    return " ".join(m.group(1).split())


def render(name: str, description: str, tools: list[str] | None, body: str) -> str:
    meta: dict = {"name": name, "description": description}
    if tools is not None:
        meta["tools"] = ", ".join(tools)
    front = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=10_000).strip()
    return f"---\n{front}\n---\n\n{body}"


def build_one(spec: AgentSpec) -> tuple[str, str]:
    fiche = fiche_path(spec).read_text(encoding="utf-8")
    name = PREFIX + spec.slug
    desc = f"Agent Maths AI Team ({spec.slug}). {mission_text(fiche)}"
    return name, render(name, desc, spec.tools, PREAMBLE + fiche)


def build_director() -> tuple[str, str]:
    raw = DIRECTOR_SRC.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n\n(.*)\Z", raw, flags=re.S)
    if not m:
        raise ValueError("director.md : en-tête YAML manquant")
    meta = yaml.safe_load(m.group(1))
    return meta["name"], raw


def build_all(out: Path = AGENTS_OUT) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    written = []
    items = [build_one(s) for s in SPECS] + [build_director()]
    for name, text in items:
        p = out / f"{name}.md"
        p.write_text(text, encoding="utf-8")
        written.append(p)
    return written


def parse_agent(path: Path) -> tuple[dict, str]:
    m = re.match(r"---\n(.*?)\n---\n\n(.*)\Z", path.read_text(encoding="utf-8"), flags=re.S)
    if not m:
        raise ValueError(f"{path}: en-tête YAML invalide")
    return yaml.safe_load(m.group(1)), m.group(2)


def check_up_to_date(out: Path = AGENTS_OUT) -> list[str]:
    """Compare les fichiers présents avec ce que la génération produirait."""
    problems = []
    for name, text in [build_one(s) for s in SPECS] + [build_director()]:
        p = out / f"{name}.md"
        if not p.is_file():
            problems.append(f"manquant : {p.relative_to(ROOT)}")
        elif p.read_text(encoding="utf-8") != text:
            problems.append(f"désynchronisé : {p.relative_to(ROOT)}")
    return problems
