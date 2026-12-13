"""Non-régression du skill allégé `agents-prof-maths-eco` (le skill original reste intact)."""
import hashlib
import re
import zipfile

import pytest

from maths_ai_team.paths import ROOT, SKILL_DIR

ECO = ROOT / "skills" / "agents-prof-maths-eco"
ECO_ARCHIVE = ROOT / "agents-prof-maths-eco.skill"


def _sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _tokens(paths):
    return sum(len(p.read_text(encoding="utf-8")) for p in paths) / 3.5


def test_frontmatter_and_name():
    txt = (ECO / "SKILL.md").read_text(encoding="utf-8")
    assert txt.startswith("---\nname: agents-prof-maths-eco\n")
    assert "description:" in txt.split("---")[1]


def test_skill_md_is_short():
    n = len((ECO / "SKILL.md").read_text(encoding="utf-8").splitlines())
    assert n <= 90, f"SKILL.md trop long : {n} lignes"


def test_every_path_cited_in_skill_md_exists():
    txt = (ECO / "SKILL.md").read_text(encoding="utf-8")
    cites = re.findall(r"`((?:references|scripts|assets)/[^`\s]+?)`", txt)
    assert cites
    manquants = [c for c in cites if "<" not in c and "..." not in c and "*" not in c and not (ECO / c).exists()]
    assert manquants == []


def test_routing_table_files_exist():
    """Chaque fiche d'agent 01..14 existe et est citée dans la table de routage."""
    txt = (ECO / "SKILL.md").read_text(encoding="utf-8")
    fiches = sorted((ECO / "references" / "agents").glob("*.md"))
    assert len(fiches) == 14
    for f in fiches:
        assert f.name[:2] in txt or f.name in txt, f"{f.name} absent du routage"


def test_teacher_scripts_and_programmes_unchanged():
    # md_to_docx.py est volontairement différent (cartes, pas d'en-tête/pied, bandeau Nom/Prénom) :
    # voir test_md_to_docx_cartes_et_entete ; l'original reste intact (verify-skill).
    for name in ("validate_seq_json.py", "check_hors_programme.py"):
        assert _sha(ECO / "scripts" / name) == _sha(SKILL_DIR / "scripts" / name), name
    for p in (SKILL_DIR / "references" / "programmes").iterdir():
        assert _sha(ECO / "references" / "programmes" / p.name) == _sha(p), p.name


def test_dev_tools_not_packaged():
    assert not (ECO / "scripts" / "build_reference_docx.py").exists()
    assert not list(ECO.rglob("__pycache__"))


def test_common_block_deduplicated():
    for f in (ECO / "references" / "agents").glob("*.md"):
        assert "Entrées communes" not in f.read_text(encoding="utf-8"), f.name


def test_lazy_loading_rule_present():
    txt = (ECO / "SKILL.md").read_text(encoding="utf-8")
    assert "UNIQUEMENT" in txt and "un seul appel parallèle" in txt
    assert "hors_programme.json" in txt


# Règles métier du professeur qui ne doivent pas disparaître dans la version allégée.
REGLES = [
    ("references/agents/02-evaluation.md", ["20 exactement", "2 pts", "4 niveaux", "Correction détaillée"]),
    ("references/agents/10-createdocmaths.md", ["Somme des durées des phases", "imgs", "$...$", "validate_seq_json.py", "`prete`"]),
    ("references/agents/01-programme-bo.md", ["< 15 mots", "source non trouvée dans le dossier", "limites explicites"]),
    ("references/agents/12-cahier-de-textes.md", ["Texte brut", "École Directe ou Pronote"]),
    ("references/agents/13-bibliotheque.md", ["« Oui »", "2 occurrences", "canEdit", "lecture seule"]),
    ("references/agents/14-feuille-de-route.md", ["Ne pas recopier les énoncés", "FEUILLE DE ROUTE"]),
    ("references/agents/05-exercices.md", ["Vert", "Bleu", "Rouge", "vérifiés par code"]),
    ("references/agents/09-relecteur.md", ["Ne rien modifier", "bloquant"]),
    ("references/agents/07-tache-complexe.md", ["coopérative", "jetons"]),
    ("references/agents/06-questions-flash.md", ["année précédente", "4-6 questions"]),
    ("references/charte-graphique.md", ["#1F3A5F", "md_to_docx.py", "Calibri"]),
    ("SKILL.md", ["Aucune donnée d'élève", "check_hors_programme.py", "discriminant", "Noms de fichiers"]),
]


@pytest.mark.parametrize("rel,phrases", REGLES)
def test_business_rules_preserved(rel, phrases):
    txt = (ECO / rel).read_text(encoding="utf-8")
    for ph in phrases:
        assert ph in txt, f"« {ph} » a disparu de {rel}"


def test_validator_accepts_fixture_with_eco_scripts():
    import subprocess
    import sys

    fixture = ROOT / "tests" / "fixtures" / "sequence_fixture_valide.json"
    r = subprocess.run(
        [sys.executable, "-I", str(ECO / "scripts" / "validate_seq_json.py"), str(fixture)],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, r.stdout + r.stderr


def test_weight_reduced_for_full_sequence():
    """Séquence complète : au moins 20 % de tokens lus en moins que l'original."""
    def lus(root, agents_files, extras):
        return [root / "SKILL.md"] + [root / "references" / "agents" / a for a in agents_files] + [root / "references" / e for e in extras]

    ag = sorted(p.name for p in (ECO / "references" / "agents").glob("*.md"))
    orig = lus(SKILL_DIR, ag, ["niveaux.md", "fiche-chapitre.md", "style-prof.md", "charte-graphique.md",
                                "json-createdocmaths.md", "bibliotheque-drive.md", "programmes/00-principes.md",
                                "programmes/6eme_divisions.md"])
    eco = lus(ECO, ag, ["niveaux.md", "style-prof.md", "charte-graphique.md", "livraison-drive.md",
                        "programmes/00-principes.md", "programmes/6eme_divisions.md"])
    assert _tokens(eco) < 0.82 * _tokens(orig)  # 0,80 avant l'étape conformité (demandée par le prof)


def test_archive_matches_directory():
    if not ECO_ARCHIVE.exists():
        pytest.skip("archive non construite : python3 -I tools/build_eco_skill.py")
    with zipfile.ZipFile(ECO_ARCHIVE) as z:
        in_zip = {i.filename.removeprefix("agents-prof-maths-eco/"): hashlib.sha256(z.read(i)).hexdigest()
                  for i in z.infolist() if not i.is_dir()}
    on_disk = {p.relative_to(ECO).as_posix(): _sha(p) for p in ECO.rglob("*") if p.is_file()}
    assert in_zip == on_disk


STYLES_CHARTE = [
    "Objectif", "Activite", "Coup de pouce", "Question bilan", "Encadre Definition", "Encadre Propriete",
    "Encadre Methode", "Encadre Exemple", "Encadre Remarque", "Encadre Attention", "Encadre A retenir",
    "Parcours Vert", "Parcours Bleu", "Parcours Rouge", "Correction", "Evaluation Titre", "Bareme",
    "Note fine", "Mot cle", "Mot a trou",
]


def test_reference_docx_has_every_charte_style():
    """Le nouveau modèle Word garde les mêmes noms de styles que la charte d'origine."""
    from docx import Document

    def noms(path):
        return {s.name for s in Document(str(path)).styles}

    eco, orig = noms(ECO / "assets" / "reference.docx"), noms(SKILL_DIR / "assets" / "reference.docx")
    assert [s for s in STYLES_CHARTE if s not in eco] == []
    assert [s for s in STYLES_CHARTE if s not in orig] == []  # même liste que l'original
    charte = (ECO / "references" / "charte-graphique.md").read_text(encoding="utf-8")
    assert [s for s in STYLES_CHARTE if f"`{s}`" not in charte and s not in charte] == []


def test_md_to_docx_renders_with_v2_template(tmp_path):
    import subprocess
    import sys

    md = tmp_path / "t.md"
    md.write_text(
        "---\ntitle: Test\nsubtitle: sous-titre\n---\n\n# Partie\n\n"
        '::: {custom-style="Encadre Definition"}\n**Définition.** Un mot.\n:::\n\n'
        '::: {custom-style="Parcours Vert"}\nParcours Vert\n:::\n\nCalcul $a+b$.\n',
        encoding="utf-8",
    )
    out = tmp_path / "t.docx"
    r = subprocess.run([sys.executable, "-I", str(ECO / "scripts" / "md_to_docx.py"), str(md), str(out),
                        "--niveau", "6ème", "--chapitre", "Test", "--entete-eleve"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    from docx import Document
    doc = Document(str(out))
    used = {p.style.name for p in doc.paragraphs}
    assert {"Encadre Definition", "Parcours Vert"} <= used


def test_drive_delivery_procedure_documented():
    txt = (ECO / "references" / "livraison-drive.md").read_text(encoding="utf-8")
    for ph in ("disableConversionToGoogleType", "sha256sum", "04_Cours", "06_Exercices", "07_Evaluation", "viewUrl"):
        assert ph in txt, ph
    assert "livraison-drive.md" in (ECO / "SKILL.md").read_text(encoding="utf-8")


def test_drive_ids_come_from_the_original_skill():
    """Aucun identifiant Drive inventé : chacun figure dans le skill d'origine."""
    bloc = (ECO / "references" / "livraison-drive.md").read_text(encoding="utf-8").split("## Livraison")[0]
    ids = re.findall(r"\b[A-Za-z0-9_-]{28,36}\b", bloc)
    assert len(ids) >= 9
    original = "\n".join(p.read_text(encoding="utf-8") for p in SKILL_DIR.rglob("*.md"))
    absents = [i for i in ids if i not in original]
    assert absents == []


def test_every_md_cited_in_skill_md_exists():
    txt = (ECO / "SKILL.md").read_text(encoding="utf-8")
    for nom in set(re.findall(r"`((?:[\w./-]+/)?[\w.-]+\.md)`", txt)):
        cands = [ECO / nom, ECO / "references" / nom, ECO / "references" / "agents" / nom,
                 ECO / "references" / "programmes" / nom]
        assert any(c.exists() for c in cands), nom


def test_modes_documented_and_budgets_lazy():
    txt = (ECO / "SKILL.md").read_text(encoding="utf-8")
    for ph in ("**Essentiel**", "**Complet**", "+json", "+flash", "une seule question", "mode-essentiel.md"):
        assert ph in txt, ph
    budgets = (ECO / "references" / "mode-essentiel.md").read_text(encoding="utf-8")
    for ph in ("≤ 5 000 caractères", "sans recopier les énoncés", "relecteur"):
        assert ph in budgets, ph
    # les budgets ne sont pas dans SKILL.md (chargement à la demande)
    assert "5 000 caractères" not in txt
    assert "Essentiel" in (ECO / "references" / "agents" / "01-programme-bo.md").read_text(encoding="utf-8") or \
        "essentielle" in (ECO / "references" / "agents" / "01-programme-bo.md").read_text(encoding="utf-8")


def test_essential_mode_is_much_lighter_than_original_full():
    orig = [SKILL_DIR / "SKILL.md"] + sorted((SKILL_DIR / "references" / "agents").glob("*.md")) + [
        SKILL_DIR / "references" / f for f in ("niveaux.md", "fiche-chapitre.md", "style-prof.md", "charte-graphique.md",
                                               "json-createdocmaths.md", "bibliotheque-drive.md")] + [
        SKILL_DIR / "references" / "programmes" / f for f in ("00-principes.md", "6eme_divisions.md")]
    r = ECO / "references"
    ess = [ECO / "SKILL.md", r / "livraison-drive.md", r / "mode-essentiel.md", r / "niveaux.md", r / "style-prof.md",
           r / "charte-graphique.md", r / "programmes" / "00-principes.md", r / "programmes" / "6eme_divisions.md"] + [
        r / "agents" / f for f in ("01-programme-bo.md", "02-evaluation.md", "04-cours.md", "05-exercices.md", "09-relecteur.md")]
    assert _tokens(ess) < 0.55 * _tokens(orig)


def test_md_to_docx_cartes_et_entete(tmp_path):
    import subprocess
    import sys

    from docx import Document

    md = tmp_path / "c.md"
    md.write_text("# Titre\n\n:::cartes\njaune | Je comprends | Reformule.\nvert | Je calcule | Pose.\nbleu | Je vérifie | Plausible ?\n:::\n",
                  encoding="utf-8")
    script = str(ECO / "scripts" / "md_to_docx.py")
    out = tmp_path / "c.docx"
    r = subprocess.run([sys.executable, "-I", script, str(md), str(out), "--entete-eleve"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    doc = Document(str(out))
    # aucun en-tête ni pied de page
    sec = doc.sections[0]
    assert not "".join(p.text for p in sec.header.paragraphs).strip()
    assert not "".join(p.text for p in sec.footer.paragraphs).strip()
    # bandeau : Nom et Prénom, pas de Classe
    haut = doc.paragraphs[0].text
    assert "Nom" in haut and "Prénom" in haut and "Classe" not in haut
    # 3 cartes colorées, sans marqueur résiduel, 2 colonnes, pas de ligne d'en-tête vide
    xml = doc.element.xml
    for fond in ("FFF6CC", "DDF3E4", "DCE9FA"):
        assert fond in xml, fond
    assert "{jaune}" not in xml and "COUP DE POUCE N° 1" in xml and "COUP DE POUCE N° 3" in xml
    tbl = doc.tables[0]
    assert len(tbl.rows) == 2 and tbl.rows[0].cells[0].text.startswith("COUP DE POUCE N° 1")
    # sans l'option : pas de bandeau
    out2 = tmp_path / "d.docx"
    subprocess.run([sys.executable, "-I", script, str(md), str(out2)], check=True, capture_output=True)
    assert not Document(str(out2)).paragraphs[0].text.startswith("Nom")


def test_consignes_eleve_epure_et_flash_projete():
    flash = (ECO / "references" / "agents" / "06-questions-flash.md").read_text(encoding="utf-8")
    assert "vidéoprojecteur" in flash and "cahier" in flash
    assert "ardoise" not in flash.replace("pas d'ardoise", "").replace("jamais d'ardoise", "")
    charte = (ECO / "references" / "charte-graphique.md").read_text(encoding="utf-8")
    assert ":::cartes" in charte and "Fiche élève épurée" in charte and "sans en-tête ni pied" in charte
