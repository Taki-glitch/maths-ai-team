#!/usr/bin/env python3
"""Génère le modèle Word de la charte graphique (assets/reference.docx).

Usage : python3 -I build_reference_docx.py sortie.docx
Nécessite pandoc (pour récupérer les styles de base) et python-docx.
Les styles créés sont utilisables dans Word et par pandoc (custom-style).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

# --- Palette de la charte -------------------------------------------------
MARINE = "1F3A5F"      # titres, bandeaux
ACCENT = "2E75B6"      # sous-titres, filets
CIEL = "E8EEF7"        # fond des définitions
VERT = "2E9E5B"        # parcours vert / méthode
BLEU = "2F6DB5"        # parcours bleu / propriété
ROUGE = "C0392B"       # parcours rouge
ORANGE = "D9822B"      # attention
GRIS = "F2F2F2"        # exemples
JAUNE = "FFF6DD"       # remarque / coup de pouce
TEXTE = "222222"
FONT = "Calibri"


def rgb(hexa):
    return RGBColor.from_string(hexa)


def set_border(pPr, side, color, size=8, space=4):
    bdr = pPr.find(qn("w:pBdr"))
    if bdr is None:
        bdr = OxmlElement("w:pBdr")
        pPr.append(bdr)
    el = OxmlElement(f"w:{side}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(size))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    bdr.append(el)


def set_shading(pPr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def para_style(doc, name, base="Normal", size=11, bold=False, italic=False, color=TEXTE,
               before=0, after=6, left=0.0, fill=None, bar=None, box=None, align=None, keep_next=False):
    st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    st.base_style = get_style(doc, base)
    st.font.name = FONT
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.font.size = Pt(size)
    st.font.bold = bold
    st.font.italic = italic
    st.font.color.rgb = rgb(color)
    pf = st.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.left_indent = Cm(left)
    pf.keep_with_next = keep_next
    if align is not None:
        pf.alignment = align
    pPr = st.element.get_or_add_pPr()
    if box:
        for side in ("top", "left", "bottom", "right"):
            set_border(pPr, side, box, size=6, space=6)
    if bar:
        set_border(pPr, "left", bar, size=36, space=8)
    if fill:
        set_shading(pPr, fill)
    return st


def get_style(doc, name):
    for s in doc.styles:
        if s.name == name:
            return s
    raise KeyError(name)


def restyle(doc, name, **kw):
    """Modifie un style existant (Normal, Heading 1…)."""
    st = get_style(doc, name)
    st.font.name = FONT
    rPr = st.element.get_or_add_rPr()
    rf = rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rPr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    if "size" in kw:
        st.font.size = Pt(kw["size"])
    if "bold" in kw:
        st.font.bold = kw["bold"]
    if "italic" in kw:
        st.font.italic = kw["italic"]
    if "color" in kw:
        st.font.color.rgb = rgb(kw["color"])
    pf = st.paragraph_format
    if "before" in kw:
        pf.space_before = Pt(kw["before"])
    if "after" in kw:
        pf.space_after = Pt(kw["after"])
    if "align" in kw:
        pf.alignment = kw["align"]
    pPr = st.element.get_or_add_pPr()
    if kw.get("underline_color"):
        set_border(pPr, "bottom", kw["underline_color"], size=8, space=2)
    if kw.get("fill"):
        set_shading(pPr, kw["fill"])
    return st


def add_field(run, instr):
    for t, txt in (("begin", None), (None, instr), ("end", None)):
        if t:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), t)
            run._r.append(fc)
        else:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = txt
            run._r.append(it)


def build(out):
    tmp = Path(tempfile.mkdtemp()) / "base.docx"
    with open(tmp, "wb") as f:
        f.write(subprocess.run(["pandoc", "-o", "/dev/stdout", "--print-default-data-file", "reference.docx"],
                               capture_output=True, check=True).stdout)
    doc = Document(str(tmp))

    # Page A4, marges 2 cm
    for s in doc.sections:
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = Cm(2)
        s.top_margin, s.bottom_margin = Cm(2.2), Cm(2)
        s.header_distance = Cm(1)
        s.footer_distance = Cm(0.9)

    # Styles de base
    for n in ("Normal", "Body Text", "First Paragraph", "Compact"):
        restyle(doc, n, size=11, color=TEXTE, after=6)
    restyle(doc, "Title", size=22, bold=True, color="FFFFFF", before=0, after=10,
            align=WD_ALIGN_PARAGRAPH.CENTER, fill=MARINE)
    restyle(doc, "Subtitle", size=13, italic=True, color=ACCENT, after=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    restyle(doc, "Heading 1", size=16, bold=True, color=MARINE, before=16, after=6, underline_color=ACCENT)
    restyle(doc, "Heading 2", size=13, bold=True, color=ACCENT, before=12, after=4)
    restyle(doc, "Heading 3", size=11.5, bold=True, color=MARINE, before=8, after=3)
    for n in ("Heading 1", "Heading 2", "Heading 3"):
        get_style(doc, n).paragraph_format.keep_with_next = True

    # Encadrés de cours
    para_style(doc, "Encadre Definition", size=11, before=6, after=6, left=0.3, fill=CIEL, bar=MARINE)
    para_style(doc, "Encadre Propriete", size=11, before=6, after=6, left=0.3, fill="EAF2FB", bar=BLEU)
    para_style(doc, "Encadre Methode", size=11, before=6, after=6, left=0.3, fill="E9F6EE", bar=VERT)
    para_style(doc, "Encadre Exemple", size=11, before=6, after=6, left=0.3, fill=GRIS, bar="7F7F7F")
    para_style(doc, "Encadre Remarque", size=10.5, italic=True, before=4, after=4, left=0.3, fill=JAUNE, bar="E0B93A")
    para_style(doc, "Encadre Attention", size=11, before=6, after=6, left=0.3, fill="FCEFE1", bar=ORANGE)
    para_style(doc, "Encadre A retenir", size=11.5, bold=True, before=8, after=8, left=0.3, color=MARINE,
               box=MARINE, fill="F6F9FD")
    # Activité, consignes, aides
    para_style(doc, "Activite", size=11, before=6, after=6, left=0.3, fill="FFFFFF", box=ACCENT)
    para_style(doc, "Objectif", size=11, italic=True, color=MARINE, before=4, after=8, left=0.3, fill="FDF1E3", bar=ORANGE)
    para_style(doc, "Coup de pouce", size=10.5, before=4, after=6, left=0.3, fill=JAUNE, bar="E0B93A")
    para_style(doc, "Question bilan", size=11, bold=True, before=8, after=8, left=0.3, color=MARINE, box=ORANGE)
    # Parcours différenciés
    para_style(doc, "Parcours Vert", size=12, bold=True, color="FFFFFF", before=12, after=6, left=0.3, fill=VERT,
               keep_next=True)
    para_style(doc, "Parcours Bleu", size=12, bold=True, color="FFFFFF", before=12, after=6, left=0.3, fill=BLEU,
               keep_next=True)
    para_style(doc, "Parcours Rouge", size=12, bold=True, color="FFFFFF", before=12, after=6, left=0.3, fill=ROUGE,
               keep_next=True)
    # Correction, évaluation
    para_style(doc, "Correction", size=10.5, before=2, after=4, left=0.3, color="1B5E20", bar=VERT)
    para_style(doc, "Bareme", size=10, color=MARINE, before=2, after=2)
    para_style(doc, "Evaluation Titre", size=12, bold=True, color=MARINE, before=12, after=4, keep_next=True)
    para_style(doc, "Note fine", size=9, italic=True, color="666666", before=0, after=2)

    # Styles de caractères
    cs = doc.styles.add_style("Mot cle", WD_STYLE_TYPE.CHARACTER)
    cs.font.bold = True
    cs.font.color.rgb = rgb(MARINE)
    cs2 = doc.styles.add_style("Mot a trou", WD_STYLE_TYPE.CHARACTER)
    cs2.font.color.rgb = rgb(ROUGE)
    cs2.font.bold = True

    # Tableaux : pandoc applique le style "Table"
    if "Table" in [s.name for s in doc.styles]:
        tst = get_style(doc, "Table")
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
            e.set(qn("w:color"), "9DB2CC")
            borders.append(e)
        tblPr.append(borders)

    # En-tête et pied de page
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0] if sec.header.paragraphs else sec.header.add_paragraph()
    hp.text = "Mathématiques"
    for r in hp.runs:
        r.font.size = Pt(9)
        r.font.color.rgb = rgb(ACCENT)
        r.font.name = FONT
    set_border(hp._p.get_or_add_pPr(), "bottom", ACCENT, size=6, space=2)
    fp = sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("Page ")
    r.font.size = Pt(9)
    r.font.color.rgb = rgb("666666")
    r2 = fp.add_run()
    r2.font.size = Pt(9)
    r2.font.color.rgb = rgb("666666")
    add_field(r2, "PAGE")

    doc.save(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    build(sys.argv[1])
    print("Modèle écrit :", sys.argv[1])
