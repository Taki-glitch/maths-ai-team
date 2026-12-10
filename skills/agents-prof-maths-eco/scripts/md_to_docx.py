#!/usr/bin/env python3
"""Convertit un fichier Markdown en Word (.docx) avec la charte graphique du professeur.

Usage :
  python3 -I md_to_docx.py entree.md sortie.docx [--niveau "1ère"] [--chapitre "Modélisation quadratique"]
                           [--entete-eleve] [--reference chemin/reference.docx]

- Les formules LaTeX ($...$ et $$...$$) deviennent des équations Word natives, modifiables.
- Les encadrés s'écrivent avec des blocs pandoc, par exemple :
    ::: {custom-style="Encadre Definition"}
    **Définition.** Une fonction affine est ...
    :::
  Styles disponibles : voir references/charte-graphique.md.
- --entete-eleve ajoute en haut de la première page une ligne « Nom : ..... Prénom : ..... »
  (évaluations et documents à rendre seulement).
- Cartes coup de pouce colorées (à découper) :
    :::cartes
    jaune | Je comprends | Reformule l'énoncé avec tes mots.
    orange | Je choisis une méthode | Quelle propriété du cours peux-tu utiliser ?
    :::
  Couleurs : jaune, orange, rouge, vert, bleu, violet. Pas de « | » dans le texte d'une carte.

Version éco (dérivée du script d'origine, qui reste intact dans skills/agents-prof-maths/) :
  pas d'en-tête ni de pied de page ; bandeau élève réduit à Nom / Prénom ; cartes coup de pouce.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
DEFAULT_REF = HERE.parent / "assets" / "reference.docx"
MARINE = "1F3A5F"
ACCENT = "2E75B6"

# couleur -> (fond clair, bordure, texte du titre)
CARTES = {
    "jaune": ("FFF6CC", "E0B000", "7A5C00"),
    "orange": ("FFE8D2", "E67E22", "8A4300"),
    "rouge": ("FCE0DE", "C0392B", "8E1F14"),
    "vert": ("DDF3E4", "2E9E5B", "1B6B3C"),
    "bleu": ("DCE9FA", "2F6DB5", "1B4B8A"),
    "violet": ("EBE0F7", "7D4FB0", "55307F"),
}
BREAK = "`<w:r><w:br/></w:r>`{=openxml}"


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def student_banner(doc):
    """Une seule ligne : Nom : ........ Prénom : ........ (évaluations seulement)."""
    first = doc.paragraphs[0]
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(14)
    pf.tab_stops.add_tab_stop(Cm(8.6), WD_TAB_ALIGNMENT.LEFT, WD_TAB_LEADER.DOTS)
    pf.tab_stops.add_tab_stop(Cm(17.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    for texte in ("Nom :", "\t     Prénom :", "\t"):
        r = p.add_run(texte)
        r.bold = texte.strip().endswith(":")
        r.font.size = Pt(11)
        r.font.name = "Calibri"
        r.font.color.rgb = RGBColor.from_string(MARINE)
    first._p.addprevious(p._p)


def style_tables(doc):
    """En-têtes de tableaux : fond ciel, texte gras marine. Les tableaux de cartes sont traités à part."""
    for tbl in doc.tables:
        if not tbl.rows or _est_cartes(tbl):
            continue
        for cell in tbl.rows[0].cells:
            shade(cell, "E8EEF7")
            for p in cell.paragraphs:
                for r in p.runs:
                    r.bold = True
                    r.font.color.rgb = RGBColor.from_string(MARINE)


# ---------------------------------------------------------------- cartes coup de pouce
def expand_cartes(texte):
    """Remplace chaque bloc :::cartes par un tableau Markdown de 2 colonnes (marqueurs {couleur})."""

    def un_bloc(m):
        cartes = []
        for ligne in m.group(1).splitlines():
            if not ligne.strip():
                continue
            champs = [c.strip() for c in ligne.split("|", 2)]
            if len(champs) != 3 or champs[0].lower() not in CARTES:
                sys.exit(f"Carte invalide (attendu : couleur | titre | texte, couleur parmi "
                         f"{', '.join(CARTES)}) : {ligne}")
            cartes.append((champs[0].lower(), champs[1], champs[2].replace("|", "\\|")))
        cellules = [f"{{{c}}} **Carte {i} · {t}** {BREAK} {x}" for i, (c, t, x) in enumerate(cartes, 1)]
        if len(cellules) % 2:
            cellules.append("")
        lignes = ["| | |", "|:---|:---|"]
        lignes += [f"| {cellules[i]} | {cellules[i + 1]} |" for i in range(0, len(cellules), 2)]
        return "\n" + "\n".join(lignes) + "\n"

    return re.sub(r"(?ms)^:::\s*cartes\s*\n(.*?)^:::\s*$", un_bloc, texte)


_MARQ = re.compile(r"^\{(" + "|".join(CARTES) + r")\}\s*")


def _est_cartes(tbl):
    return any(_MARQ.match(c.text.strip()) for row in tbl.rows for c in row.cells)


def _retirer_prefixe(par, n):
    for r in par.runs:
        if n <= 0:
            break
        coupe = min(n, len(r.text))
        r.text = r.text[coupe:]
        n -= coupe


def _bordures(cell, couleur):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcBorders")):
        tcPr.remove(old)
    b = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single" if couleur else "nil")
        if couleur:
            e.set(qn("w:sz"), "18")
            e.set(qn("w:space"), "0")
            e.set(qn("w:color"), couleur)
        b.append(e)
    tcPr.append(b)


def style_cartes(doc):
    for tbl in doc.tables:
        if not _est_cartes(tbl):
            continue
        # ligne d'en-tête vide : supprimée
        if all(not c.text.strip() for c in tbl.rows[0].cells):
            tbl._tbl.remove(tbl.rows[0]._tr)
        tblPr = tbl._tbl.tblPr
        for old in tblPr.findall(qn("w:tblBorders")):
            tblPr.remove(old)
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:val"), "nil")
            borders.append(e)
        tblPr.append(borders)
        for balise, attrs in (("w:tblCellSpacing", {"w:w": "160", "w:type": "dxa"}),):
            e = OxmlElement(balise)
            for k, v in attrs.items():
                e.set(qn(k), v)
            tblPr.append(e)
        mar = OxmlElement("w:tblCellMar")
        for side, w in (("top", 110), ("left", 160), ("bottom", 110), ("right", 160)):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:w"), str(w))
            e.set(qn("w:type"), "dxa")
            mar.append(e)
        tblPr.append(mar)
        for row in tbl.rows:
            trPr = row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:cantSplit"))
            for cell in row.cells:
                par = cell.paragraphs[0]
                m = _MARQ.match(cell.text.strip())
                if not m:  # case vide (nombre impair de cartes)
                    _bordures(cell, None)
                    continue
                fond, bord, titre = CARTES[m.group(1)]
                _retirer_prefixe(par, m.end())
                shade(cell, fond)
                _bordures(cell, bord)
                for r in par.runs:  # le titre (premier passage en gras) prend la couleur de la carte
                    if r.bold:
                        r.font.color.rgb = RGBColor.from_string(titre)
                        r.font.size = Pt(11.5)
                        break


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entree")
    ap.add_argument("sortie")
    ap.add_argument("--niveau", default="")
    ap.add_argument("--chapitre", default="")
    ap.add_argument("--entete-eleve", action="store_true")
    ap.add_argument("--reference", default=str(DEFAULT_REF))
    a = ap.parse_args()

    source = expand_cartes(Path(a.entree).read_text(encoding="utf-8"))
    cmd = ["pandoc", "-f", "markdown+tex_math_dollars+fenced_divs+bracketed_spans+pipe_tables+raw_attribute",
           "-t", "docx", "--reference-doc", a.reference, "--resource-path",
           str(Path(a.entree).resolve().parent) + ":.", "-o", a.sortie]
    r = subprocess.run(cmd, input=source, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(1)
    doc = Document(a.sortie)
    style_tables(doc)
    style_cartes(doc)
    if a.entete_eleve:
        student_banner(doc)
    doc.core_properties.title = a.chapitre or doc.core_properties.title
    doc.core_properties.subject = " — ".join(x for x in ("Mathématiques", a.niveau) if x)
    doc.save(a.sortie)
    print("Document écrit :", a.sortie)


if __name__ == "__main__":
    main()
