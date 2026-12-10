#!/usr/bin/env python3
"""Génère le modèle Word de la charte « v2 » (skills/agents-prof-maths-eco/assets/reference.docx).

Usage : python3 tools/build_reference_docx_eco.py [sortie.docx]

Réutilise les fonctions du script du professeur (skills/agents-prof-maths/scripts/build_reference_docx.py,
lu sans être modifié). Les NOMS de styles sont identiques à ceux de la charte d'origine :
le Markdown écrit par les agents ne change pas, seul le rendu change.

Principes v2 : titre sans aplat marine (moins d'encre, plus lisible), interlignage 1,15,
encadrés plus aérés avec barre colorée, parcours Vert/Bleu/Rouge en teinte claire + barre
(lisibles en noir et blanc), tableaux avec marges internes, pied « Page N / M ».
"""
import sys

sys.dont_write_bytecode = True  # ne rien écrire (même un cache) dans le skill d'origine

import importlib.util
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parents[1]
ORIG = ROOT / "skills" / "agents-prof-maths" / "scripts" / "build_reference_docx.py"
DEFAULT_OUT = ROOT / "skills" / "agents-prof-maths-eco" / "assets" / "reference.docx"

spec = importlib.util.spec_from_file_location("build_reference_orig", ORIG)
o = importlib.util.module_from_spec(spec)
spec.loader.exec_module(o)

# --- Palette v2 -------------------------------------------------------------
MARINE, ACCENT = "1F3A5F", "2E75B6"
VERT, BLEU, ROUGE, ORANGE = "2E9E5B", "2F6DB5", "C0392B", "D9822B"
TEXTE = "222222"
GRIS_BLEU = "5A6B7F"
LIGNE = 1.08  # interlignage (1,15 allongeait le cours de 6 à 8 pages)


def spaced(st, before, after, left=None, right=None, line=LIGNE):
    pf = st.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.line_spacing = line
    if left is not None:
        pf.left_indent = Cm(left)
    if right is not None:
        pf.right_indent = Cm(right)
    return st


def boite(doc, name, fill, bar, size=11, bold=False, italic=False, color=TEXTE, before=7, after=7):
    st = o.para_style(doc, name, size=size, bold=bold, italic=italic, color=color,
                      before=before, after=after, left=0.45, fill=fill, bar=bar)
    return spaced(st, before, after, left=0.45, right=0.25)


def cadre(doc, name, fill, box, size=11, bold=False, color=TEXTE, before=8, after=8):
    st = o.para_style(doc, name, size=size, bold=bold, color=color, before=before, after=after,
                      left=0.3, fill=fill, box=box)
    return spaced(st, before, after, left=0.3, right=0.3)


def build(out):
    tmp = Path(tempfile.mkdtemp()) / "base.docx"
    with open(tmp, "wb") as f:
        f.write(subprocess.run(["pandoc", "-o", "/dev/stdout", "--print-default-data-file", "reference.docx"],
                               capture_output=True, check=True).stdout)
    doc = Document(str(tmp))

    for s in doc.sections:
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = Cm(2.0)
        s.top_margin, s.bottom_margin = Cm(2.2), Cm(2.0)
        s.header_distance, s.footer_distance = Cm(1.1), Cm(1.0)

    # Texte courant
    for n in ("Normal", "Body Text", "First Paragraph", "Compact"):
        o.restyle(doc, n, size=11, color=TEXTE, after=6)
        o.get_style(doc, n).paragraph_format.line_spacing = LIGNE

    # Titre : texte marine, filet d'accent, sans aplat
    o.restyle(doc, "Title", size=24, bold=True, color=MARINE, before=0, after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
    pPr = o.get_style(doc, "Title").element.get_or_add_pPr()
    o.set_border(pPr, "bottom", ACCENT, size=18, space=6)
    o.restyle(doc, "Subtitle", size=12.5, italic=False, bold=False, color=GRIS_BLEU, before=4, after=14,
              align=WD_ALIGN_PARAGRAPH.LEFT)
    o.restyle(doc, "Heading 1", size=17, bold=True, color=MARINE, before=20, after=6, underline_color=ACCENT)
    o.restyle(doc, "Heading 2", size=13.5, bold=True, color=ACCENT, before=14, after=4)
    o.restyle(doc, "Heading 3", size=12, bold=True, color=MARINE, before=10, after=3)
    for n in ("Heading 1", "Heading 2", "Heading 3"):
        o.get_style(doc, n).paragraph_format.keep_with_next = True

    # Encadrés de cours : teinte claire + barre colorée, plus aérés
    boite(doc, "Encadre Definition", "EAF1FA", MARINE)
    boite(doc, "Encadre Propriete", "E3EEFB", BLEU)
    boite(doc, "Encadre Methode", "E7F5EC", VERT)
    boite(doc, "Encadre Exemple", "F4F4F4", "8A8A8A")
    boite(doc, "Encadre Remarque", "FFF8E1", "E0B93A", size=10.5, before=7, after=7)
    boite(doc, "Encadre Attention", "FDEDE0", ORANGE)
    cadre(doc, "Encadre A retenir", "F3F7FC", MARINE, size=11.5, bold=True, color=MARINE)
    # Activité, consignes, aides
    cadre(doc, "Activite", "FFFFFF", ACCENT)
    boite(doc, "Objectif", "FFF3E0", ORANGE, color=MARINE, bold=True, before=6, after=10)
    boite(doc, "Coup de pouce", "FFF8E1", "E0B93A", size=10.5, before=6, after=8)
    cadre(doc, "Question bilan", "FFFFFF", ORANGE, bold=True, color=MARINE)
    # Parcours : teinte claire, barre épaisse, texte coloré (lisible en noir et blanc)
    for nom, fill, bar, txt in (("Vert", "E7F5EC", VERT, "1E6B3E"), ("Bleu", "E3EEFB", BLEU, "1F4E8C"),
                                ("Rouge", "FBE9E7", ROUGE, "922B21")):
        st = o.para_style(doc, f"Parcours {nom}", size=12.5, bold=True, color=txt, before=16, after=8,
                          left=0.45, fill=fill, bar=bar, keep_next=True)
        spaced(st, 16, 8, left=0.45, right=0.25)
    # Correction, évaluation
    st = o.para_style(doc, "Correction", size=10.5, color="1B5E20", before=4, after=6, left=0.45, fill="F3FAF5",
                      bar=VERT)
    spaced(st, 4, 6, left=0.45, right=0.25)
    spaced(o.para_style(doc, "Bareme", size=10, color=MARINE, before=2, after=2), 2, 2)
    st = o.para_style(doc, "Evaluation Titre", size=12.5, bold=True, color=MARINE, before=16, after=5,
                      keep_next=True)
    o.set_border(st.element.get_or_add_pPr(), "bottom", ACCENT, size=4, space=2)
    spaced(st, 16, 5)
    o.para_style(doc, "Note fine", size=9, italic=True, color="666666", before=0, after=2)

    cs = doc.styles.add_style("Mot cle", WD_STYLE_TYPE.CHARACTER)
    cs.font.bold = True
    cs.font.color.rgb = o.rgb(MARINE)
    cs2 = doc.styles.add_style("Mot a trou", WD_STYLE_TYPE.CHARACTER)
    cs2.font.color.rgb = o.rgb(ROUGE)
    cs2.font.bold = True

    # Tableaux : filets clairs et marges internes
    if "Table" in [s.name for s in doc.styles]:
        tst = o.get_style(doc, "Table")
        tblPr = tst.element.find(qn("w:tblPr"))
        if tblPr is None:
            tblPr = OxmlElement("w:tblPr")
            tst.element.append(tblPr)
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), "4")
            e.set(qn("w:space"), "0")
            e.set(qn("w:color"), "B7C7DD")
            borders.append(e)
        tblPr.append(borders)
        mar = OxmlElement("w:tblCellMar")
        for side, w in (("top", 70), ("left", 110), ("bottom", 70), ("right", 110)):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:w"), str(w))
            e.set(qn("w:type"), "dxa")
            mar.append(e)
        tblPr.append(mar)

    # En-tête (texte remplacé par md_to_docx) et pied « Page N / M »
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0] if sec.header.paragraphs else sec.header.add_paragraph()
    hp.text = "Mathématiques"
    for r in hp.runs:
        r.font.size, r.font.name = Pt(9), o.FONT
        r.font.color.rgb = o.rgb(GRIS_BLEU)
    o.set_border(hp._p.get_or_add_pPr(), "bottom", "B7C7DD", size=6, space=3)
    # style « Footer » : le résultat des champs PAGE/NUMPAGES hérite de la taille et de la couleur
    try:
        fst = o.get_style(doc, "Footer")
    except KeyError:
        fst = doc.styles.add_style("Footer", WD_STYLE_TYPE.PARAGRAPH)
        fst.base_style = o.get_style(doc, "Normal")
    fst.font.size, fst.font.name = Pt(9), o.FONT
    fst.font.color.rgb = o.rgb("666666")
    fp = sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
    fp.style = fst
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for txt, field in (("Page ", None), (None, "PAGE"), (" / ", None), (None, "NUMPAGES")):
        r = fp.add_run(txt or "")
        r.font.size = Pt(9)
        r.font.color.rgb = o.rgb("666666")
        if field:
            o.add_field(r, field)

    doc.save(out)


if __name__ == "__main__":
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    dest.parent.mkdir(parents=True, exist_ok=True)
    build(str(dest))
    print("Modèle écrit :", dest)
