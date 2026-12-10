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
  Format complet : couleur | Thème | Texte (paragraphes séparés par //) | ➔ Action à faire | Pied (facultatif)
  Rendu : en-tête teinté « COUP DE POUCE N° i » + étiquette du thème, texte, encadré d'action
  à barre colorée, pied discret, contour en pointillés. Couleurs : jaune, orange, rouge, vert,
  bleu, violet. Pas de « | » dans le texte d'une carte.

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
            ch = [c.strip() for c in ligne.split("|")]
            if len(ch) < 3 or len(ch) > 5 or ch[0].lower() not in CARTES:
                sys.exit(f"Carte invalide (attendu : couleur | thème | texte [| action [| pied]], couleur parmi "
                         f"{', '.join(CARTES)}) : {ligne}")
            cartes.append(ch + [""] * (5 - len(ch)))
        cellules = []
        for coul, theme, texte_c, action, pied in cartes:
            morceaux = [f"{{{coul.lower()}}} {theme}"]
            morceaux += ["T§ " + p.strip() for p in texte_c.split("//") if p.strip()]
            if action:
                morceaux.append("A§ " + action)
            if pied:
                morceaux.append("P§ " + pied)
            cellules.append(f" {BREAK} ".join(morceaux))
        if len(cellules) % 2:
            cellules.append("")
        lignes = ["| | |", "|:---|:---|"]
        lignes += [f"| {cellules[i]} | {cellules[i + 1]} |" for i in range(0, len(cellules), 2)]
        return "\n" + "\n".join(lignes) + "\n"

    return re.sub(r"(?ms)^:::\s*cartes\s*\n(.*?)^:::\s*$", un_bloc, texte)


_MARQ = re.compile(r"^\{(" + "|".join(CARTES) + r")\}\s*")


def _est_cartes(tbl):
    return any(_MARQ.match(c.text.strip()) for row in tbl.rows for c in row.cells)


def _bordures(cell, couleur, val="single", sz="18"):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcBorders")):
        tcPr.remove(old)
    b = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), val if couleur else "nil")
        if couleur:
            e.set(qn("w:sz"), sz)
            e.set(qn("w:space"), "0")
            e.set(qn("w:color"), couleur)
        b.append(e)
    tcPr.append(b)


def _bordure_par(pPr, side, couleur, sz, val="single", space="4"):
    bdr = pPr.find(qn("w:pBdr"))
    if bdr is None:
        bdr = OxmlElement("w:pBdr")
        pPr.append(bdr)
    e = OxmlElement(f"w:{side}")
    e.set(qn("w:val"), val)
    e.set(qn("w:sz"), str(sz))
    e.set(qn("w:space"), space)
    e.set(qn("w:color"), couleur)
    bdr.append(e)


def _fond_par(pPr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def _mise_en_forme_run(r, taille, couleur=None, gras=False):
    rPr = r.get_or_add_rPr()
    for tag, val in (("w:sz", int(taille * 2)), ("w:szCs", int(taille * 2))):
        e = OxmlElement(tag)
        e.set(qn("w:val"), str(val))
        rPr.append(e)
    if couleur:
        e = OxmlElement("w:color")
        e.set(qn("w:val"), couleur)
        rPr.append(e)
    if gras:
        rPr.insert(0, OxmlElement("w:b"))


def _decouper(par):
    """Découpe un paragraphe aux sauts de ligne (w:br) ; renvoie la liste des listes d'éléments."""
    groupes, courant = [], []
    for el in list(par._p):
        if el.tag == qn("w:pPr"):
            continue
        if el.tag == qn("w:r") and el.find(qn("w:br")) is not None:
            groupes.append(courant)
            courant = []
        else:
            courant.append(el)
    groupes.append(courant)
    return groupes


def _texte_groupe(els):
    return "".join(t.text or "" for e in els for t in e.iter(qn("w:t")))


def _retirer_prefixe_els(els, n):
    for e in els:
        for t in e.iter(qn("w:t")):
            if n <= 0:
                return
            coupe = min(n, len(t.text or ""))
            t.text = (t.text or "")[coupe:]
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            n -= coupe


def _retirer_espaces_debut(els):
    for e in els:
        for t in e.iter(qn("w:t")):
            if t.text and t.text.strip():
                t.text = t.text.lstrip()
                return
            t.text = ""


def _nouveau_par(cell_tc, els, **kw):
    from docx.text.paragraph import Paragraph
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    p.append(pPr)
    for e in els:
        p.append(e)
    cell_tc.append(p)
    par = Paragraph(p, None)
    return par, pPr


def _ind_esp(pPr, gauche, droite, avant=0, apres=0):
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), str(avant))
    sp.set(qn("w:after"), str(apres))
    pPr.append(sp)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), str(gauche))
    ind.set(qn("w:right"), str(droite))
    pPr.append(ind)


def _carte(cell, num, coul):
    fond, bord, titre = CARTES[coul]
    tc = cell._tc
    groupes = _decouper(cell.paragraphs[0])
    for p in list(tc.findall(qn("w:p"))):
        tc.remove(p)
    theme = _texte_groupe(groupes[0]).strip()
    theme = _MARQ.sub("", theme)
    # en-tête : fond teinté, « COUP DE POUCE N° i » à gauche, étiquette du thème à droite
    par, pPr = _nouveau_par(tc, [])
    _fond_par(pPr, fond)
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "right")
    tab.set(qn("w:pos"), str(int(7.7 * 567)))
    tabs.append(tab)
    pPr.insert(0, tabs)
    _ind_esp(pPr, 140, 140, 110, 110)
    r1 = par.add_run(f"COUP DE POUCE N° {num}")
    _mise_en_forme_run(r1._r, 10, titre, True)
    par.add_run("\t")
    r2 = par.add_run(f" {theme} ")
    _mise_en_forme_run(r2._r, 9, titre, True)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "FFFFFF")
    r2._r.get_or_add_rPr().append(shd)
    for els in groupes[1:]:
        txt = _texte_groupe(els)
        k = txt.index("§")
        genre = txt[k - 1:k + 1]
        _retirer_prefixe_els(els, k + 1)
        _retirer_espaces_debut(els)
        par, pPr = _nouveau_par(tc, els)
        if genre == "A§":
            _bordure_par(pPr, "left", bord, 24, space="6")
            _fond_par(pPr, "F5F6F8")
            _ind_esp(pPr, 330, 200, 100, 140)
            for r in par.runs:
                _mise_en_forme_run(r._r, 10.5, None, True)
            for r in par._p.iter(qn("w:r")):
                pass
        elif genre == "P§":
            _bordure_par(pPr, "top", "D5D9E0", 4, space="4")
            _ind_esp(pPr, 140, 140, 60, 40)
            for r in par.runs:
                _mise_en_forme_run(r._r, 8.5, "6B7280")
        else:
            _ind_esp(pPr, 140, 140, 90, 60)
            for r in par.runs:
                _mise_en_forme_run(r._r, 10.5)
    if not tc.findall(qn("w:p")):
        tc.append(OxmlElement("w:p"))


def style_cartes(doc):
    for tbl in doc.tables:
        if not _est_cartes(tbl):
            continue
        if all(not c.text.strip() for c in tbl.rows[0].cells):
            tbl._tbl.remove(tbl.rows[0]._tr)
        tblPr = tbl._tbl.tblPr
        for tag in ("w:tblBorders", "w:tblCellMar", "w:tblCellSpacing"):
            for old in tblPr.findall(qn(tag)):
                tblPr.remove(old)
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:val"), "nil")
            borders.append(e)
        tblPr.append(borders)
        sp = OxmlElement("w:tblCellSpacing")
        sp.set(qn("w:w"), "200")
        sp.set(qn("w:type"), "dxa")
        tblPr.append(sp)
        mar = OxmlElement("w:tblCellMar")
        for side in ("top", "left", "bottom", "right"):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:w"), "0")
            e.set(qn("w:type"), "dxa")
            mar.append(e)
        tblPr.append(mar)
        num = 0
        for row in tbl.rows:
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for cell in row.cells:
                m = _MARQ.match(cell.text.strip())
                if not m:
                    _bordures(cell, None)
                    continue
                num += 1
                coul = m.group(1)
                _carte(cell, num, coul)
                tcPr = cell._tc.get_or_add_tcPr()
                for old in tcPr.findall(qn("w:shd")):
                    tcPr.remove(old)
                _bordures(cell, CARTES[coul][1], val="dashed", sz="8")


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
