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
- --entete-eleve ajoute un bandeau Nom / Prénom / Classe en haut de la première page.
"""
import argparse
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
DEFAULT_REF = HERE.parent / "assets" / "reference.docx"
MARINE = "1F3A5F"
ACCENT = "2E75B6"


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def header_text(doc, text):
    for sec in doc.sections:
        hp = sec.header.paragraphs[0] if sec.header.paragraphs else sec.header.add_paragraph()
        for r in list(hp.runs):
            r._r.getparent().remove(r._r)
        run = hp.add_run(text)
        run.font.size = Pt(9)
        run.font.name = "Calibri"
        run.font.color.rgb = RGBColor.from_string(ACCENT)


def student_banner(doc):
    first = doc.paragraphs[0]
    tbl = doc.add_table(rows=1, cols=3)
    tbl.autofit = False
    labels = ["NOM :", "Prénom :", "Classe :"]
    widths = [Cm(7), Cm(6), Cm(4)]
    for cell, lab, w in zip(tbl.rows[0].cells, labels, widths):
        cell.width = w
        p = cell.paragraphs[0]
        run = p.add_run(lab)
        run.bold = True
        run.font.size = Pt(11)
        run.font.name = "Calibri"
        run.font.color.rgb = RGBColor.from_string(MARINE)
        shade(cell, "E8EEF7")
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideV"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "8")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), MARINE)
        borders.append(e)
    tblPr.append(borders)
    first._p.addprevious(tbl._tbl)
    spacer = OxmlElement("w:p")
    first._p.addprevious(spacer)


def style_tables(doc):
    """En-têtes de tableaux : fond ciel, texte gras marine, cellules centrées."""
    for tbl in doc.tables:
        if not tbl.rows:
            continue
        for cell in tbl.rows[0].cells:
            shade(cell, "E8EEF7")
            for p in cell.paragraphs:
                for r in p.runs:
                    r.bold = True
                    r.font.color.rgb = RGBColor.from_string(MARINE)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entree")
    ap.add_argument("sortie")
    ap.add_argument("--niveau", default="")
    ap.add_argument("--chapitre", default="")
    ap.add_argument("--entete-eleve", action="store_true")
    ap.add_argument("--reference", default=str(DEFAULT_REF))
    a = ap.parse_args()

    cmd = ["pandoc", a.entree, "-f", "markdown+tex_math_dollars+fenced_divs+bracketed_spans+pipe_tables",
           "-t", "docx", "--reference-doc", a.reference, "-o", a.sortie]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(1)
    doc = Document(a.sortie)
    parts = ["Mathématiques"] + [x for x in (a.niveau, a.chapitre) if x]
    header_text(doc, " — ".join(parts))
    style_tables(doc)
    if a.entete_eleve:
        student_banner(doc)
    doc.save(a.sortie)
    print("Document écrit :", a.sortie)


if __name__ == "__main__":
    main()
