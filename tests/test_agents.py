import re

import pytest

from maths_ai_team import agents_build as ab
from maths_ai_team.paths import AGENTS_OUT, AGENTS_SRC


def test_14_fiches_sources():
    assert len(list(AGENTS_SRC.glob("*.md"))) == 14


def test_15_agents_generated():
    files = sorted(p.name for p in AGENTS_OUT.glob("*.md"))
    assert len(files) == 15
    assert "directeur-pedagogique.md" in files
    assert sum(f.startswith("maths-") for f in files) == 14


def test_agents_up_to_date_with_fiches():
    assert ab.check_up_to_date() == []


@pytest.mark.parametrize("spec", ab.SPECS, ids=lambda s: s.slug)
def test_fiche_reprise_telle_quelle(spec):
    fiche = ab.fiche_path(spec).read_text(encoding="utf-8")
    meta, body = ab.parse_agent(AGENTS_OUT / f"{ab.PREFIX}{spec.slug}.md")
    assert body.endswith(fiche), "le texte de la fiche doit être repris sans modification"
    assert meta["name"] == ab.PREFIX + spec.slug
    assert meta["description"].startswith("Agent Maths AI Team")
    assert len(meta["description"]) > 60
    assert re.fullmatch(r"[a-z]+(-[a-z]+)*", meta["name"])


def test_relecteur_ne_peut_pas_ecrire():
    meta, _ = ab.parse_agent(AGENTS_OUT / "maths-relecteur.md")
    tools = [t.strip() for t in meta["tools"].split(",")]
    assert not {"Write", "Edit"} & set(tools)


def test_drive_agents_heritent_des_outils_mcp():
    for slug in ("bibliotheque", "feuille-de-route"):
        meta, _ = ab.parse_agent(AGENTS_OUT / f"maths-{slug}.md")
        assert "tools" not in meta


def test_directeur():
    meta, body = ab.parse_agent(AGENTS_OUT / "directeur-pedagogique.md")
    assert meta["name"] == "directeur-pedagogique"
    assert "ordre de mission" in body
    assert "ne peut pas en appeler un autre" in body


def test_agents_references_existent_dans_le_skill():
    """Chaque chemin `references/...` ou `scripts/...` cité par une fiche existe dans le skill."""
    from maths_ai_team.paths import SKILL_DIR

    manquants = []
    for p in AGENTS_SRC.glob("*.md"):
        for ref in re.findall(r"`((?:references|scripts)/[\w\-./]+?)`", p.read_text(encoding="utf-8")):
            ref = ref.rstrip(".")
            if "*" in ref or ref.endswith("/"):
                continue
            if not (SKILL_DIR / ref).exists():
                manquants.append((p.name, ref))
    assert manquants == []
