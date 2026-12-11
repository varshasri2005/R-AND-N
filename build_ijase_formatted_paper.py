import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Colors matching MP668632.pdf
NAVY_HEX = "002060"
LINE_HEX = "000066"
ABSTRACT_BG_HEX = "E2E7FA"
TABLE_HDR_HEX = "FABF8F"

NAVY_RGB = RGBColor(0x00, 0x20, 0x60)
BLACK_RGB = RGBColor(0x00, 0x00, 0x00)
WHITE_RGB = RGBColor(0xFF, 0xFF, 0xFF)


def set_run_font(run, name="Cambria", size=10, bold=False, italic=False, color=BLACK_RGB):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:cs"), name)
    rFonts.set(qn("w:eastAsia"), name)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side, spec in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        el = OxmlElement(f"w:{side}")
        if spec is None:
            el.set(qn("w:val"), "none")
        else:
            val, sz, color = spec
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)


def set_para_bottom_border(para, color_hex=LINE_HEX, sz=8):
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(sz))
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color_hex)
    pBdr.append(bottom)
    pPr.append(pBdr)


def set_para_top_bottom_borders(para, color_hex="000000", sz=4):
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    for side in ("top", "bottom"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), str(sz))
        b.set(qn("w:space"), "2")
        b.set(qn("w:color"), color_hex)
        pBdr.append(b)
    pPr.append(pBdr)


def add_page_number_field(para, font_size=9.5):
    run = para.add_run()
    set_run_font(run, size=font_size, bold=True)
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = " PAGE "
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_vml_vertical_line(para, left_pt, top_pt, height_pt, color_hex="#000066", stroke_pt="1pt"):
    vml = f"""
    <w:pict {nsdecls("w")} xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
      <v:line id="vline_{int(left_pt)}" style="position:absolute;z-index:1;mso-position-horizontal-relative:page;mso-position-vertical-relative:page"
              from="{left_pt}pt,{top_pt}pt" to="{left_pt}pt,{top_pt + height_pt}pt"
              strokecolor="{color_hex}" strokeweight="{stroke_pt}"/>
    </w:pict>
    """
    run = para.add_run()
    run._r.append(parse_xml(vml))


def add_vml_research_article_badge(para):
    # Top-right vertical dark-navy badge matching MP668632.pdf page 1
    vml = f"""
    <w:pict {nsdecls("w")} xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
      <v:rect id="ra_badge"
              style="position:absolute;left:546pt;top:64pt;width:22pt;height:152pt;z-index:2;
                     mso-position-horizontal-relative:page;mso-position-vertical-relative:page"
              fillcolor="#002060" strokecolor="#002060">
        <v:textbox style="layout-flow:vertical;mso-layout-flow-alt:bottom-to-top;mso-rotate-with-shape:t;
                          mso-text-scale:100%" inset="1pt,4pt,1pt,4pt">
          <w:txbxContent>
            <w:p>
              <w:pPr><w:jc w:val="center"/></w:pPr>
              <w:r>
                <w:rPr>
                  <w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/>
                  <w:color w:val="FFFFFF"/>
                  <w:sz w:val="22"/>
                  <w:szCs w:val="22"/>
                </w:rPr>
                <w:t>RESEARCH ARTICLE</w:t>
              </w:r>
            </w:p>
          </w:txbxContent>
        </v:textbox>
      </v:rect>
    </w:pict>
    """
    run = para.add_run()
    run._r.append(parse_xml(vml))


def build_header_content(header, is_first_page=False, is_even_page=False):
    header.is_linked_to_previous = False
    p = header.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.57), WD_ALIGN_PARAGRAPH.RIGHT)

    r1 = p.add_run("Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and XAI")
    set_run_font(r1, size=9, bold=True, italic=True, color=BLACK_RGB)
    r_tab = p.add_run("\tPage ")
    set_run_font(r_tab, size=9, bold=True, italic=False, color=BLACK_RGB)
    add_page_number_field(p, font_size=9)

    set_para_bottom_border(p, color_hex=LINE_HEX, sz=8)

    # Vertical page margin accent line matching MP668632.pdf (outside text margins)
    if is_even_page:
        add_vml_vertical_line(p, left_pt=50, top_pt=62, height_pt=736)
    else:
        add_vml_vertical_line(p, left_pt=543, top_pt=62, height_pt=736)

    if is_first_page:
        add_vml_research_article_badge(p)


def build_footer_content(footer, is_first_page=False):
    footer.is_linked_to_previous = False
    # Remove default empty paragraph spacing
    p0 = footer.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(2)

    if is_first_page:
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_ca = p0.add_run("*Corresponding Author: jamunadevic@kongu.ac.in   |   Co-Author: varshasrik.23msc@kongu.edu\n")
        set_run_font(r_ca, size=8.5, bold=True, italic=True, color=BLACK_RGB)
        r_dt = p0.add_run("Department of Computer Technology - PG, Kongu Engineering College, Perundurai, Erode - 638060, Tamil Nadu, India")
        set_run_font(r_dt, size=8.5, bold=False, italic=False, color=BLACK_RGB)
        set_para_top_bottom_borders(p0, color_hex="000000", sz=4)

        p_auth = footer.add_paragraph()
        p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_auth.paragraph_format.space_before = Pt(2)
        p_auth.paragraph_format.space_after = Pt(2)
        ra = p_auth.add_run("Varshasri K & C. Jamunadevi")
        set_run_font(ra, size=9.5, bold=True, italic=True, color=BLACK_RGB)
    else:
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        ra = p0.add_run("Varshasri K & C. Jamunadevi")
        set_run_font(ra, size=9.5, bold=True, italic=True, color=BLACK_RGB)

    # Bottom Navy Bar matching MP668632.pdf
    tbl = footer.add_table(rows=1, cols=2, width=Inches(6.57))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    c0, c1 = tbl.rows[0].cells[0], tbl.rows[0].cells[1]
    c0.width = Inches(3.37)
    c1.width = Inches(3.20)
    for cell, text, align in [
        (c0, "Department of Computer Technology - PG", WD_ALIGN_PARAGRAPH.LEFT),
        (c1, "Kongu Engineering College, Perundurai", WD_ALIGN_PARAGRAPH.RIGHT),
    ]:
        set_cell_shading(cell, NAVY_HEX)
        set_cell_margins(cell, top=25, bottom=25, left=100, right=100)
        set_cell_borders(cell, None, None, None, None)
        cp = cell.paragraphs[0]
        cp.alignment = align
        cp.paragraph_format.space_before = Pt(0)
        cp.paragraph_format.space_after = Pt(0)
        cr = cp.add_run(text)
        set_run_font(cr, size=8.5, bold=True, color=WHITE_RGB)


def configure_section_columns(section, num_cols=1, space_dxa=400):
    sectPr = section._sectPr
    cols = sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        sectPr.append(cols)
    cols.set(qn("w:num"), str(num_cols))
    cols.set(qn("w:space"), str(space_dxa))


def add_continuous_section(doc, num_cols=2):
    sec = doc.add_section(WD_SECTION.CONTINUOUS)
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.92)
    sec.bottom_margin = Inches(0.88)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)
    sec.header_distance = Inches(0.40)
    sec.footer_distance = Inches(0.28)
    sec.different_first_page_header_footer = False
    sec.header.is_linked_to_previous = True
    sec.even_page_header.is_linked_to_previous = True
    sec.footer.is_linked_to_previous = True
    sec.even_page_footer.is_linked_to_previous = True
    configure_section_columns(sec, num_cols=num_cols, space_dxa=380)
    return sec


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, size=11, bold=True, color=NAVY_RGB)
    return p


def add_sub_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(5.5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, size=10.5, bold=True, italic=True, color=NAVY_RGB)
    return p


def add_body_para(doc, text, indent=True, space_after=3):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.09
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.15)
    r = p.add_run(text)
    set_run_font(r, size=9.8, color=BLACK_RGB)
    return p


def add_bullet_para(doc, lead, body_text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.18)
    p.paragraph_format.first_line_indent = Inches(-0.13)
    p.paragraph_format.space_before = Pt(0.5)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.09
    rb = p.add_run("\u2022 ")
    set_run_font(rb, size=9.8, bold=True, color=BLACK_RGB)
    if lead:
        rl = p.add_run(lead + " ")
        set_run_font(rl, size=9.8, bold=True, color=BLACK_RGB)
    rt = p.add_run(body_text)
    set_run_font(rt, size=9.8, color=BLACK_RGB)
    return p


def add_equation(doc, eq_text, eq_num):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(1.48), WD_ALIGN_PARAGRAPH.CENTER)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(3.14), WD_ALIGN_PARAGRAPH.RIGHT)
    r = p.add_run(f"\t{eq_text}\t({eq_num})")
    set_run_font(r, name="Cambria", size=9.5, italic=True, color=BLACK_RGB)
    return p


def add_figure(doc, img_path, fig_num, caption_text, width_in=2.82):
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"Missing image: {img_path}")
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(1.5)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(4.5)
    r_lbl = p_cap.add_run(f"Figure {fig_num}: ")
    set_run_font(r_lbl, size=9, bold=True, color=BLACK_RGB)
    r_txt = p_cap.add_run(caption_text)
    set_run_font(r_txt, size=9, color=BLACK_RGB)


def add_styled_table(doc, table_num, caption_text, headers, rows, col_widths):
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(3)
    p_cap.paragraph_format.keep_with_next = True
    r_lbl = p_cap.add_run(f"Table {table_num}: ")
    set_run_font(r_lbl, size=9.5, bold=True, color=BLACK_RGB)
    r_txt = p_cap.add_run(caption_text)
    set_run_font(r_txt, size=9.5, color=BLACK_RGB)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    border_spec = ("single", 4, "000000")

    # Header row
    hdr_cells = tbl.rows[0].cells
    # Repeat table header if split across pages
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))

    for j, h_text in enumerate(headers):
        cell = hdr_cells[j]
        cell.width = Inches(col_widths[j])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, TABLE_HDR_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=70, right=70)
        set_cell_borders(cell, border_spec, border_spec, border_spec, border_spec)
        cp = cell.paragraphs[0]
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(0)
        cp.paragraph_format.space_after = Pt(0)
        cp.paragraph_format.keep_with_next = True
        cr = cp.add_run(h_text)
        set_run_font(cr, size=8.5, bold=True, color=BLACK_RGB)

    # Data rows (keep all rows except last row attached via keep_with_next so table stays intact!)
    for i, row_data in enumerate(rows):
        row = tbl.rows[i + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(OxmlElement("w:cantSplit"))
        is_highlight = (i == 0 and table_num == 3)  # Bold proposed row in Table 3
        is_last = (i == len(rows) - 1)
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            cell.width = Inches(col_widths[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=38, bottom=38, left=70, right=70)
            set_cell_borders(cell, border_spec, border_spec, border_spec, border_spec)
            cp = cell.paragraphs[0]
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER if (table_num == 3 and j > 0) or (table_num == 1 and j == 0) else WD_ALIGN_PARAGRAPH.LEFT
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            cp.paragraph_format.line_spacing = 1.04
            if not is_last:
                cp.paragraph_format.keep_with_next = True
            cr = cp.add_run(val)
            set_run_font(cr, size=8.3, bold=is_highlight, color=BLACK_RGB)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_reference(doc, num, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.32)
    p.paragraph_format.first_line_indent = Inches(-0.32)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.32), WD_ALIGN_PARAGRAPH.LEFT)
    rn = p.add_run(f"[{num}]\t")
    set_run_font(rn, size=9, bold=False, color=BLACK_RGB)
    rt = p.add_run(text)
    set_run_font(rt, size=9, color=BLACK_RGB)


def build_paper():
    doc = docx.Document()

    # Enable odd/even page differentiation for mirror vertical borders
    doc.settings.odd_and_even_pages_header_footer = True

    # Configure Section 0 (Single-column Front Matter on Page 1)
    sec0 = doc.sections[0]
    sec0.page_width = Inches(8.27)
    sec0.page_height = Inches(11.69)
    sec0.top_margin = Inches(0.92)
    sec0.bottom_margin = Inches(0.88)
    sec0.left_margin = Inches(0.85)
    sec0.right_margin = Inches(0.85)
    sec0.header_distance = Inches(0.40)
    sec0.footer_distance = Inches(0.28)
    sec0.different_first_page_header_footer = True

    build_header_content(sec0.first_page_header, is_first_page=True, is_even_page=False)
    build_header_content(sec0.header, is_first_page=False, is_even_page=False)
    build_header_content(sec0.even_page_header, is_first_page=False, is_even_page=True)

    build_footer_content(sec0.first_page_footer, is_first_page=True)
    build_footer_content(sec0.footer, is_first_page=False)
    build_footer_content(sec0.even_page_footer, is_first_page=False)

    # ------------------------------------------------------------------
    # TITLE, AUTHORS, AFFILIATION (Centered, MP668632.pdf Style)
    # ------------------------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(2)
    p_title.paragraph_format.space_after = Pt(6)
    rt = p_title.add_run("Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and Explainable AI")
    set_run_font(rt, size=16, bold=True, color=NAVY_RGB)

    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(0)
    p_auth.paragraph_format.space_after = Pt(2)
    ra1 = p_auth.add_run("Varshasri K, C. Jamunadevi")
    set_run_font(ra1, size=11.5, bold=True, color=BLACK_RGB)
    ra_star = p_auth.add_run("*")
    ra_star.font.superscript = True
    set_run_font(ra_star, size=9, bold=True, color=BLACK_RGB)

    p_aff = doc.add_paragraph()
    p_aff.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aff.paragraph_format.space_before = Pt(0)
    p_aff.paragraph_format.space_after = Pt(8)
    raff = p_aff.add_run("Department of Computer Technology - PG, Kongu Engineering College,\nPerundurai, Erode - 638060, Tamil Nadu, India")
    set_run_font(raff, size=10.5, color=BLACK_RGB)

    # ------------------------------------------------------------------
    # SHADED ABSTRACT & KEYWORDS BOX (MP668632.pdf Style)
    # ------------------------------------------------------------------
    abs_tbl = doc.add_table(rows=1, cols=1)
    abs_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    abs_tbl.autofit = False
    acell = abs_tbl.rows[0].cells[0]
    acell.width = Inches(6.57)
    set_cell_shading(acell, ABSTRACT_BG_HEX)
    set_cell_margins(acell, top=80, bottom=80, left=110, right=110)
    set_cell_borders(acell, top=("single", 8, LINE_HEX), bottom=("single", 8, LINE_HEX), left=None, right=None)

    ap1 = acell.paragraphs[0]
    ap1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    ap1.paragraph_format.space_before = Pt(0)
    ap1.paragraph_format.space_after = Pt(5)
    ap1.paragraph_format.line_spacing = 1.12
    r_ab_lbl = ap1.add_run("ABSTRACT: ")
    set_run_font(r_ab_lbl, size=10, bold=True, color=NAVY_RGB)
    r_ab_txt = ap1.add_run(
        "This study presents an automated framework that predicts stress levels among adults using data collected exclusively from smartphones. "
        "The system leverages relevant digital behavior metrics measured across repeated 3-hour temporal windows, including application usage patterns, "
        "screen interaction duration, and the consistency of Bluetooth and Wi-Fi signals. Existing stress assessment processes depend heavily on wearable "
        "devices that are costly, intrusive, and uncomfortable for continuous daily use. To address these limitations, a reliable data pipeline is constructed "
        "in which feature selection, scaling, and class imbalance are resolved using Variance Thresholding, ANOVA F-tests, RobustScaler, and the Synthetic "
        "Minority Over-sampling Technique (SMOTE). The proposed system is implemented in Python using Scikit-learn, Imbalanced-learn, XGBoost, LightGBM, "
        "CatBoost, SHAP, and LIME. A stacking ensemble classifier integrates Extra Trees, LightGBM, XGBoost, CatBoost, and Support Vector Machine (SVM) "
        "as base learners, paired with a Logistic Regression meta-learner. Evaluated on the StudentLife dataset, the proposed framework achieves 89.24% "
        "accuracy and an 88.91% F1-score, while Explainable AI techniques interpret model predictions to make the system transparent, reliable, and scalable."
    )
    set_run_font(r_ab_txt, size=9.8, color=BLACK_RGB)

    ap2 = acell.add_paragraph()
    ap2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    ap2.paragraph_format.space_before = Pt(0)
    ap2.paragraph_format.space_after = Pt(5)
    r_kw_lbl = ap2.add_run("KEYWORDS: ")
    set_run_font(r_kw_lbl, size=9.8, bold=True, color=NAVY_RGB)
    r_kw_txt = ap2.add_run(
        "Passive Sensing, Smartphone Behavioral Data, Stress Detection, Stacking Ensemble, Machine Learning, Explainable AI, SHAP, LIME"
    )
    set_run_font(r_kw_txt, size=9.8, color=BLACK_RGB)

    ap3 = acell.add_paragraph()
    ap3.alignment = WD_ALIGN_PARAGRAPH.LEFT
    ap3.paragraph_format.space_before = Pt(2)
    ap3.paragraph_format.space_after = Pt(0)
    r_cr = ap3.add_run("© 2026 Department of Computer Technology - PG, Kongu Engineering College. All rights reserved.")
    set_run_font(r_cr, size=8.8, bold=True, color=NAVY_RGB)

    sp_after_abs = doc.add_paragraph()
    sp_after_abs.paragraph_format.space_before = Pt(0)
    sp_after_abs.paragraph_format.space_after = Pt(4)

    # ------------------------------------------------------------------
    # TWO-COLUMN BODY STARTS HERE
    # ------------------------------------------------------------------
    add_continuous_section(doc, num_cols=2)

    # SECTION 1: INTRODUCTION
    add_section_heading(doc, "1. INTRODUCTION")
    add_body_para(
        doc,
        "In contemporary society, smartphones accompany individuals throughout their daily routines and can unobtrusively capture behavioral patterns without adding user burden. "
        "Traditionally, stress assessment relied on clinical consultations and subjective questionnaires. Today, passive smartphone telemetry enables continuous measurement of an "
        "individual's \"digital phenotype,\" reflecting daily habits, application engagement, and environmental transitions."
    )
    add_body_para(
        doc,
        "Several practical challenges arise when analyzing smartphone usage records. Behavioral logs vary substantially across individuals, and missing observations or irregular "
        "interaction patterns can complicate numerical modeling. Ensemble machine learning techniques, particularly stacking, can combine complementary classifiers to estimate "
        "stress levels reliably from such behavioral variations while minimizing false positives. Optimizing stacking ensembles together with Explainable Artificial Intelligence (XAI) "
        "for accurate and interpretable stress prediction is the central focus of this study."
    )
    add_body_para(
        doc,
        "Unmanaged chronic stress poses serious risks to adult health, contributing to cardiovascular disorders, metabolic dysfunction, anxiety, depression, and reduced workplace or "
        "academic productivity. Conventional stress monitoring depends on laboratory instruments or dedicated wearables such as the Empatica E4 wristband, electroencephalography (EEG) "
        "headsets, and the RespiBAN chest strap. Although physiological wearables yield accurate biomarkers, continuous wear causes discomfort during sleep or exercise and imposes "
        "frequent battery charging burdens."
    )
    add_body_para(
        doc,
        "Digital phenotyping via smartphones offers a practical, non-intrusive alternative because adults carry their phones throughout the day. Device locking counts, application "
        "launches, and connectivity traces reveal daily behavioral routines without external hardware. However, smartphone-derived data often suffer from sparsity, noise, battery-saving "
        "interruptions, and severe class imbalance, as individuals spend most hours in non-stressed states. Earlier single-model smartphone approaches using Support Vector Machines (SVM) "
        "or Random Forests achieved roughly 77% accuracy and lacked behavioral interpretability. To overcome these limitations, this study develops an explainable stacking ensemble "
        "framework evaluated on the StudentLife dataset, integrating robust preprocessing, SMOTE balancing, and SHAP/LIME interpretability."
    )

    # SECTION 2: RELATED WORK
    add_section_heading(doc, "2. RELATED WORK")
    add_body_para(
        doc,
        "Automated stress detection has progressed rapidly in recent years, largely divided between high-accuracy physiological wearables and low-burden mobile sensing systems."
    )

    add_sub_heading(doc, "2.1 Physiological Sensing via Wearable Devices")
    add_body_para(
        doc,
        "Balancing sensing accuracy against user comfort has been a recurring research theme. Traditional studies relying on heart rate variability (HRV) and electrodermal activity (EDA) "
        "achieved high accuracy under controlled conditions. Dubey et al. [3] applied deep learning models to wearable HRV signals for real-time stress classification, while Lee et al. [8] "
        "demonstrated subject-independent physiological modeling. Kim et al. [7] combined systematic feature selection with machine learning on multi-modal wearable data."
    )
    add_body_para(
        doc,
        "Similarly, Sharma et al. [13] evaluated chest- and wrist-mounted sensors on the WESAD dataset to separate baseline, stress, and amusement states. Taylor et al. [15] explored "
        "consumer smartwatches for stress recognition, and Xiang et al. [16] fused time- and frequency-domain physiological features using deep networks, while Schreiber et al. [12] "
        "examined multi-modal wearable data challenges. Despite strong predictive performance, wearable systems remain physically intrusive, require regular charging, and suffer from "
        "long-term adherence drop-off."
    )

    add_sub_heading(doc, "2.2 Passive Sensing from Smartphones for Mental Health")
    add_body_para(
        doc,
        "Smartphone digital phenotyping offers a passive, hardware-free monitoring pathway. Early StudentLife studies linked mobile usage trends to student well-being and academic "
        "outcomes. However, Bello-Orgaz et al. [1] demonstrated that while clinical EDA/HRV pipelines approached near-perfect accuracy, transitioning to smartphone-only data with "
        "conventional classifiers such as K-Nearest Neighbors (KNN) reduced accuracy to approximately 77.19%."
    )
    add_body_para(
        doc,
        "Gmelch et al. [5] conducted a pilot study detecting stress from contactless smartphone interactions such as typing speed and touch pressure during emotion-evoking tasks, "
        "though limited to controlled settings rather than continuous daily monitoring. Singh et al. [14] and Nguyen et al. [9] further highlighted how academic pressure alters digital "
        "technology habits in university cohorts while noting real-world deployment challenges."
    )

    add_sub_heading(doc, "2.3 Advanced Machine Learning and Ensemble Techniques")
    add_body_para(
        doc,
        "Enhancing smartphone stress prediction without exhausting device resources requires efficient tabular modeling. Chen et al. [2] emphasized lightweight edge-compatible architectures "
        "that preserve smartphone battery life over continuous multi-hour windows. Ensemble methods lower variance and curb overfitting compared with single models or heavy deep networks. "
        "Patel et al. [10] conducted a meta-analysis confirming that gradient boosting methods consistently outperform conventional classifiers such as SVM and Naive Bayes on tabular "
        "stress datasets, while Perumalsamy et al. [11] demonstrated gains from multi-model ensemble aggregation."
    )

    add_sub_heading(doc, "2.4 Explainability and Data Challenges in Digital Phenotyping")
    add_body_para(
        doc,
        "Psychological datasets exhibit strong class imbalance because acute stress episodes occur far less frequently than normal daily states, biasing unadjusted classifiers toward "
        "the majority class. Garcia et al. [4] explored contrastive pretraining to mitigate label scarcity, while Johnson et al. [6] emphasized that algorithmic opacity prevents clinical "
        "adoption when practitioners cannot verify why a stress alert was triggered. Although a few works apply post-hoc interpretability to survey datasets, comprehensive dual-level "
        "SHAP and LIME explanations on continuous 3-hour passive smartphone telemetry remain scarce. Table 1 summarizes the comparative findings of existing literature."
    )

    # FULL-WIDTH TABLE 1 (Switch to 1 column briefly)
    add_continuous_section(doc, num_cols=1)
    t1_headers = ["Ref.", "Authors (Year)", "Methodology / Models", "Sensing Modality", "Key Limitation Addressed"]
    t1_rows = [
        ["[1]", "Bello-Orgaz et al. (2026)", "KNN, RF, XGBoost, MLP, TabPFN, CNN", "Smartphone & Wearables", "Smartphone-only accuracy (~77.19%), lacks XAI"],
        ["[2]", "Chen et al. (2025)", "Lightweight edge ML framework", "Mobile Sensing", "Focuses on battery efficiency; lacks ensemble stacking"],
        ["[3]", "Dubey et al. (2026)", "CNN / DNN on HRV signals", "Wearable Sensors", "Depends on intrusive physiological wearable hardware"],
        ["[4]", "Garcia et al. (2025)", "Contrastive self-supervised pretraining", "Wearables & Surveys", "Black-box representations; lacks local/global XAI"],
        ["[5]", "Gmelch et al. (2025)", "Touch & typing dynamics with ML", "Smartphone (Controlled)", "Evaluated only in short emotion-evoking tasks"],
        ["[6]", "Johnson et al. (2026)", "Systematic review of AI & sensors", "Physiological Survey", "Highlights lack of transparency blocking clinical trust"],
        ["[10]", "Patel et al. (2026)", "Meta-analysis (Boosting, SVM, DL)", "Tabular Stress Data", "No end-to-end smartphone stacking + XAI pipeline"],
        ["[13]", "Sharma et al. (2025)", "Supervised ML on WESAD", "Chest & Wrist Sensors", "Lab-induced stress; not passive smartphone telemetry"],
        ["[16]", "Xiang et al. (2025)", "Multi-modal time-frequency DL", "Physiological Signals", "High compute footprint unsuitable for mobile edge"],
    ]
    add_styled_table(
        doc, 1,
        "Comparative Analysis of Recent Stress Detection Approaches and Research Gaps",
        t1_headers, t1_rows, [0.42, 1.48, 1.65, 1.25, 1.77]
    )

    # Back to 2 columns
    add_continuous_section(doc, num_cols=2)

    # SECTION 3: RESEARCH GAP
    add_section_heading(doc, "3. RESEARCH GAP")
    add_body_para(
        doc,
        "Although smart devices enable continuous monitoring, existing stress detection systems reveal persistent gaps between hardware convenience, predictive accuracy, "
        "and model transparency:"
    )
    add_bullet_para(
        doc,
        "Dependency on Intrusive Hardware:",
        "High-accuracy clinical systems rely on chest straps, ECG patches, or wristbands to capture physiological signals, leading to physical discomfort, high cost, and poor daily compliance."
    )
    add_bullet_para(
        doc,
        "Inaccurate Smartphone-Only Predictions:",
        "Existing non-intrusive smartphone baselines typically plateau near 77% accuracy due to noisy telemetry and unmodeled behavioral interactions."
    )
    add_bullet_para(
        doc,
        "Opaque Black-Box Models:",
        "Many machine learning and deep learning pipelines fail to explain individual predictions. Without Explainable AI, clinicians cannot verify which behavioral patterns triggered a high-stress alert."
    )
    add_bullet_para(
        doc,
        "Sub-Optimal Preprocessing and Single Classifiers:",
        "Prior works often rely on single algorithms without systematic feature filtering or class-imbalance correction, allowing redundant variables and majority-class bias to degrade generalization."
    )

    add_body_para(doc, "To bridge these gaps, the proposed framework introduces four targeted contributions:", indent=False)
    add_bullet_para(
        doc,
        "Non-Intrusive Digital Phenotyping:",
        "Eliminates wearable hardware by modeling passive smartphone behavioral logs across 3-hour windows."
    )
    add_bullet_para(
        doc,
        "Heterogeneous Stacking Ensemble:",
        "Combines Extra Trees, XGBoost, LightGBM, CatBoost, and SVM with a Logistic Regression meta-learner, boosting test accuracy to 89.24%."
    )
    add_bullet_para(
        doc,
        "Dual-Level Explainable AI (SHAP & LIME):",
        "Explains global feature drivers and per-instance digital biomarkers behind each stress prediction."
    )
    add_bullet_para(
        doc,
        "Leakage-Free Data Pipeline:",
        "Resolves missing logs via KNN imputation, suppresses outliers via RobustScaler, filters irrelevant features via Variance Thresholding and ANOVA F-tests, and balances training classes with SMOTE."
    )

    # SECTION 4: MATERIALS AND METHODOLOGY
    add_section_heading(doc, "4. MATERIALS AND METHODOLOGY")
    add_body_para(
        doc,
        "Given a multi-modal behavioral dataset D containing passive smartphone biomarkers and stress labels, the objective is to learn a generalizable mapping function that minimizes "
        "classification error across noisy, high-dimensional telemetry. The first layer of the architecture consists of diverse base learners, each capturing complementary structural "
        "properties of the feature space. Their out-of-fold probability predictions serve as meta-features for a second-layer Logistic Regression meta-learner, which learns optimal "
        "combination weights without overfitting."
    )
    add_body_para(
        doc,
        "Because smartphone attributes span widely differing scales—such as millisecond application durations, screen lock counts, and Wi-Fi signal variance—normalization is essential. "
        "Rather than Min-Max scaling, which is sensitive to extreme usage bursts, RobustScaler standardizes features using medians and interquartile ranges. Dimensionality and sensor "
        "noise are further controlled using Variance Thresholding to discard zero-variance columns and ANOVA F-test selection to retain the most discriminative stress indicators."
    )

    add_sub_heading(doc, "4.1 General System Architecture")
    add_body_para(
        doc,
        "The end-to-end workflow begins with passive sensor ingestion and Ecological Momentary Assessment (EMA) label alignment. After cleaning missing intervals, engineering behavioral "
        "and contextual metrics, scaling, and balancing the training split, predictions from five diverse base models are fused through the stacking meta-learner, as illustrated in Fig. 1."
    )
    add_figure(
        doc,
        "extracted_img_1.png",
        1,
        "Overall System Architecture of the Proposed Stacking Ensemble Stress Prediction Framework",
        width_in=2.95,
    )

    add_sub_heading(doc, "4.2 Materials: Dataset Description")
    add_body_para(
        doc,
        "Experiments utilize the publicly available StudentLife dataset, which records continuous passive smartphone sensing and survey responses from university students across a "
        "10-week academic term. Aggregated into 3-hour temporal windows, this longitudinal dataset captures transitions between academic workload, rest, and social engagement across "
        "three primary passive sensing modalities:"
    )
    add_bullet_para(
        doc,
        "Application Usage Data:",
        "Tracks foreground application categories, launch frequencies, and total active running durations per 3-hour window."
    )
    add_bullet_para(
        doc,
        "Wi-Fi and Bluetooth Scans:",
        "Records nearby wireless access points, signal strength (RSSI) statistics, and Bluetooth device proximity counts reflecting environmental stability and social mobility."
    )
    add_bullet_para(
        doc,
        "Phone Status Telemetry:",
        "Captures screen lock/unlock events, dark-period intervals, and charging activity indicative of circadian regularity and nocturnal restlessness."
    )
    add_body_para(
        doc,
        "Ground-truth stress labels were collected through in-situ Ecological Momentary Assessment (EMA) prompts and mapped into binary stress classification states, where Level 0 "
        "denotes Normal/Low Stress and Level 1 denotes High Stress."
    )

    add_sub_heading(doc, "4.3 Input Preprocessing, Feature Engineering, and Balancing")
    add_body_para(
        doc,
        "Real-world mobile logs inevitably contain gaps caused by aggressive operating system background limits or battery depletion. Incomplete records (users u09 and u13) and "
        "duplicate rows are removed, and remaining missing values are imputed using K-Nearest Neighbors (KNN) imputation based on neighboring temporal profiles. Zero-variance features "
        "are eliminated via Variance Thresholding, followed by ANOVA F-test ranking (SelectKBest) to retain predictive behavioral markers."
    )
    add_body_para(
        doc,
        "Following an 80:20 stratified train-test split, features are scaled with RobustScaler fitted strictly on the training set. Class imbalance is addressed exclusively on the "
        "training partition using SMOTE, which synthesizes minority-class instances via nearest-neighbor interpolation rather than naive duplication, preventing data leakage into validation."
    )
    add_body_para(
        doc,
        "Contextual interaction features are engineered to enrich raw telemetry, including cumulative application running duration (capturing prolonged smartphone engagement), "
        "active application switching counts (reflecting multitasking strain), and wireless signal stability defined as:"
    )
    add_equation(doc, "Stability_WiFi = μ_WiFi / (σ_WiFi + ε)", 1)
    add_body_para(
        doc,
        "where μ_WiFi denotes mean signal strength, σ_WiFi represents its standard deviation across the 3-hour window, and ε is a small numerical constant preventing division by zero. "
        "Higher stability reflects stationary indoor routines, whereas lower stability indicates frequent environmental transitions.",
        indent=False,
    )

    add_sub_heading(doc, "4.4 Machine Learning Stacking Ensemble Architecture")
    add_body_para(
        doc,
        "Because no single classifier excels across all behavioral distributions, the proposed stacking ensemble integrates five complementary Level-1 base estimators whose out-of-fold "
        "predictions feed a Level-2 Logistic Regression meta-learner:"
    )
    add_bullet_para(
        doc,
        "Extra Trees (Extremely Randomized Trees):",
        "Introduces randomized split thresholds alongside feature subsampling across decision trees, substantially lowering prediction variance on noisy sensor logs."
    )
    add_bullet_para(
        doc,
        "XGBoost and LightGBM:",
        "Both implement gradient-boosted decision trees with complementary growth strategies. XGBoost constructs trees in a level-wise manner using second-order Taylor gradient "
        "approximation and L1/L2 regularization, whereas LightGBM uses histogram binning with Gradient-Based One-Side Sampling (GOSS) and leaf-wise splitting for rapid convergence."
    )
    add_bullet_para(
        doc,
        "CatBoost:",
        "Employs ordered boosting and symmetric (oblivious) decision trees, preventing target leakage and capturing structured categorical-like interaction patterns efficiently."
    )
    add_bullet_para(
        doc,
        "Support Vector Machine (SVM):",
        "Provides margin-based hyperplane separation as a non-tree structural counterpoint in the base layer."
    )
    add_body_para(
        doc,
        "Out-of-fold probability estimates from all five base models are concatenated as meta-features for the Logistic Regression meta-classifier, which calibrates the final decision "
        "boundary based on each learner's reliability. Key pipeline and hyperparameter settings are summarized in Table 2."
    )

    # FULL-WIDTH TABLE 2
    add_continuous_section(doc, num_cols=1)
    t2_headers = ["Pipeline Stage / Model", "Configuration / Hyperparameters", "Functional Role"]
    t2_rows = [
        ["Data Cleaning & Imputation", "Drop incomplete users (u09, u13); KNN / median imputation", "Eliminates sparse logs and preserves temporal consistency"],
        ["Feature Scaling & Selection", "RobustScaler (IQR); VarianceThreshold + ANOVA F-test (K=500)", "Suppresses sensor outliers and removes redundant features"],
        ["Class Imbalance Handling", "SMOTE (random_state=42) applied only on training fold", "Balances minority High-Stress class without test leakage"],
        ["Extra Trees (ET)", "n_estimators=300, max_depth=20, randomized splits", "Low-variance bagging baseline across sensor interactions"],
        ["XGBoost (XGB)", "n_estimators=250, lr=0.05, max_depth=8, L1/L2 reg.", "Depth-wise second-order gradient boosting"],
        ["LightGBM (LGB)", "n_estimators=250, lr=0.05, leaf-wise growth, GOSS", "Fast histogram-based gradient boosting"],
        ["CatBoost (CB)", "Ordered boosting, oblivious symmetric trees", "Leakage-free boosting on mixed behavioral telemetry"],
        ["Support Vector Machine", "RBF kernel margin classifier on scaled features", "Non-tree boundary diversity for stacking"],
        ["Meta-Learner", "Logistic Regression (5-fold CV out-of-fold stacking)", "Calibrated probability fusion of base estimators"],
    ]
    add_styled_table(
        doc, 2,
        "Preprocessing Pipeline and Stacking Ensemble Hyperparameter Specifications",
        t2_headers, t2_rows, [1.80, 2.55, 2.22]
    )

    add_continuous_section(doc, num_cols=2)

    # SECTION 5: EXPLAINABLE AI AND EVALUATION METRICS
    add_section_heading(doc, "5. EXPLAINABLE AI AND EVALUATION METRICS")

    add_sub_heading(doc, "5.1 Explainable AI Techniques (SHAP and LIME)")
    add_body_para(
        doc,
        "To resolve the black-box limitation and strengthen clinical credibility, two complementary explainability modules are integrated into the prediction pipeline:"
    )
    add_bullet_para(
        doc,
        "SHAP (SHapley Additive exPlanations):",
        "Grounded in cooperative game theory, SHAP treats each behavioral feature as a player contributing to the model output payoff, quantifying global and local feature importance "
        "consistently across the test set."
    )
    add_bullet_para(
        doc,
        "LIME (Local Interpretable Model-Agnostic Explanations):",
        "Generates local perturbations around an individual 3-hour window and fits an interpretable linear surrogate model, explaining specific alerts such as elevated stress linked "
        "to heavy late-night application switching or unstable wireless context."
    )

    add_sub_heading(doc, "5.2 Evaluation Metrics")
    add_body_para(
        doc,
        "Because stress telemetry is naturally imbalanced, evaluation combines Accuracy, Precision, Recall, and F1-Score. Accuracy measures the overall ratio of correctly classified "
        "3-hour windows:"
    )
    add_equation(doc, "Accuracy = (TP + TN) / (TP + TN + FP + FN)", 2)
    add_body_para(
        doc,
        "where TP, TN, FP, and FN denote true positives, true negatives, false positives, and false negatives, respectively. To ensure false alarms and missed stress episodes are "
        "penalized evenly, the harmonic mean of Precision and Recall (F1-Score) is computed as:",
        indent=False,
    )
    add_equation(doc, "F1 = (2 × Precision × Recall) / (Precision + Recall)", 3)

    # SECTION 6: EXPERIMENTAL RESULTS AND DISCUSSION
    add_section_heading(doc, "6. EXPERIMENTAL RESULTS AND DISCUSSION")
    add_body_para(
        doc,
        "Experimental evaluation on the 3-hour StudentLife dataset demonstrates the effectiveness of the proposed smartphone-based stress prediction framework. Using an 80:20 "
        "stratified split, the Stacking Ensemble achieves 89.24% accuracy, 89.12% precision, 89.24% recall, and an 88.91% F1-score, substantially outperforming the ~77% smartphone "
        "baseline reported in prior literature [1] as well as all individual classifiers evaluated under identical preprocessing."
    )
    add_body_para(
        doc,
        "High precision (89.12%) confirms that the ensemble identifies stressed intervals while keeping false-positive alerts low, which is essential for maintaining user trust in "
        "continuous mental health monitoring. Simultaneously, SHAP and LIME explanations reveal that application usage duration, active app counts, and Wi-Fi/Bluetooth signal "
        "variability are the primary behavioral indicators correlated with elevated stress states."
    )

    add_sub_heading(doc, "6.1 Model Performance Comparison")
    add_body_para(
        doc,
        "As summarized in Table 3 and illustrated in Fig. 2 through Fig. 5, Stacking Ensemble leads across every metric (89.24% accuracy, 88.91% F1-score), followed closely by "
        "CatBoost (88.63% accuracy, 88.12% F1-score) and Extra Trees (85.21% accuracy, 84.92% F1-score). XGBoost and LightGBM achieve 83.89% and 83.62% accuracy, respectively, "
        "confirming the benefit of combining tree-based ensembles rather than relying on a single learner."
    )

    add_figure(doc, "new_chart_1_accuracy.png", 2, "Accuracy Comparison Across Machine Learning Models (3-Hour Window)", width_in=2.82)
    add_figure(doc, "new_chart_2_f1.png", 3, "F1-Score Trend Comparison Across Evaluated Classifiers", width_in=2.82)

    add_body_para(
        doc,
        "In contrast, the standalone Support Vector Machine records the lowest performance (83.44% accuracy, 82.91% F1-score), reflecting the difficulty linear and kernel "
        "hyperplanes face when separating non-linear, multi-modal smartphone behaviors. Fig. 4 compares Precision and Recall across all six models, while Fig. 5 provides a unified "
        "Accuracy vs. F1-Score overview."
    )

    add_figure(doc, "new_chart_4_precision_recall.png", 4, "Precision and Recall Comparison of Evaluated Models", width_in=2.82)
    add_figure(doc, "proposed_model_comparison_chart.png", 5, "Grouped Accuracy and F1-Score Comparison (3-Hour Dataset)", width_in=2.82)

    # FULL-WIDTH TABLE 3 (The Precision/Recall/Accuracy/F1 table referenced in text!)
    add_continuous_section(doc, num_cols=1)
    t3_headers = ["Model", "Accuracy (%)", "Precision (%)", "Recall (%)", "F1-Score (%)"]
    t3_rows = [
        ["Stacking Ensemble (Proposed)", "89.24", "89.12", "89.24", "88.91"],
        ["CatBoost (CB)", "88.63", "88.45", "88.63", "88.12"],
        ["Extra Trees (ET)", "85.21", "85.10", "85.21", "84.92"],
        ["XGBoost (XGB)", "83.89", "83.89", "83.89", "83.89"],
        ["LightGBM (LGB)", "83.62", "83.60", "83.62", "83.62"],
        ["Support Vector Machine (SVM)", "83.44", "83.15", "83.44", "82.91"],
    ]
    add_styled_table(
        doc, 3,
        "Quantitative Performance Comparison of Proposed Stacking Ensemble and Baseline Classifiers (3-Hour Window)",
        t3_headers, t3_rows, [2.37, 1.05, 1.05, 1.05, 1.05]
    )

    add_continuous_section(doc, num_cols=2)

    add_body_para(
        doc,
        "To examine class-level errors, Fig. 6 presents the confusion matrix of the Stacking Ensemble on the held-out test split (814 true negatives, 250 true positives, 73 false "
        "positives, and 113 false negatives). The strong concentration along the main diagonal confirms that SMOTE balancing on the training fold enabled reliable recognition of "
        "high-stress intervals without sacrificing normal-state specificity."
    )
    add_figure(doc, "notebook_extracted_img_5.png", 6, "Confusion Matrix of the Proposed Stacking Ensemble Classifier", width_in=2.95)

    add_sub_heading(doc, "6.2 Insights from Explainable AI (SHAP & LIME)")
    add_body_para(
        doc,
        "Applying SHAP to the ensemble reveals which passive smartphone signals drive stress classifications. As reflected in Fig. 7, application running durations (such as "
        "totalRunning activity features), active app-switching intensity, and fluctuations in Wi-Fi and Bluetooth connectivity exert strong influence on predicted stress states. "
        "Frequent app switching aligns with cognitive distraction and task-switching fatigue, while unstable wireless signatures and irregular nocturnal mobility correspond to disrupted "
        "daily routines."
    )
    add_figure(doc, "custom_chart_shap_interaction.png", 7, "SHAP Feature Interaction and Dependency Analysis on Smartphone Telemetry", width_in=2.90)

    add_body_para(
        doc,
        "At the local level, LIME complements global SHAP rankings by attributing individual alerts to concrete behavioral shifts—for example, highlighting prolonged late-night "
        "application activity or reduced Bluetooth social proximity—providing transparent evidence for clinicians and end users."
    )

    # SECTION 7: LIMITATIONS AND FUTURE WORK
    add_section_heading(doc, "7. LIMITATIONS AND SYSTEM SCALABILITY")
    add_body_para(
        doc,
        "While the proposed framework demonstrates strong predictive accuracy without wearables, certain limitations remain. The StudentLife dataset reflects university student "
        "routines—such as exam cycles and irregular sleep schedules—which may differ from older adults or full-time corporate cohorts. Future validation will incorporate broader "
        "demographics and occupational groups to strengthen clinical generalizability. Additionally, continuous Wi-Fi and Bluetooth scanning increases mobile battery load; adaptive "
        "duty-cycled sampling can mitigate power consumption in production deployments."
    )

    add_sub_heading(doc, "7.1 Clinical Relevance and Edge Deployment Strategy")
    add_body_para(
        doc,
        "Conventional psychological screening depends on retrospective self-reports that suffer from recall bias. Longitudinal passive telemetry establishes an objective behavioral "
        "baseline; deviations such as declining social proximity or surging late-night screen engagement can trigger proactive early-warning alerts accompanied by human-readable "
        "LIME explanations (e.g., flagging elevated stress alongside a sharp rise in application switching over 72 hours)."
    )
    add_body_para(
        doc,
        "From a deployment perspective, heavy deep neural networks such as Transformers require cloud offloading, consuming battery and risking exposure of sensitive behavioral logs. "
        "By contrast, the trained tree-based base estimators and Logistic Regression meta-learner compile into compact on-device executables capable of local preprocessing and CPU/NPU "
        "inference, transmitting only encrypted stress summaries while preserving user data ownership."
    )

    # SECTION 8: CONCLUSION
    add_section_heading(doc, "8. CONCLUSION")
    add_body_para(
        doc,
        "This research demonstrates that accurate, continuous stress prediction in adults is achievable using passive smartphone telemetry alone, eliminating costly and intrusive "
        "physiological wearables. By combining RobustScaler normalization, Variance Thresholding, ANOVA F-test selection, and training-only SMOTE balancing with a heterogeneous "
        "Stacking Ensemble (Extra Trees, XGBoost, LightGBM, CatBoost, and SVM fused via Logistic Regression), the framework attains 89.24% accuracy, 89.12% precision, 89.24% recall, "
        "and an 88.91% F1-score across 3-hour windows."
    )
    add_body_para(
        doc,
        "Integrating SHAP and LIME bridges the interpretability gap of conventional black-box models, linking predictions directly to understandable digital behaviors such as "
        "application usage intensity, multitasking, and ambient connectivity stability. Overall, the proposed architecture provides a scalable, privacy-preserving, and clinically "
        "transparent foundation for everyday mental health monitoring."
    )

    # MP668632.pdf End-Matter Declarations
    add_sub_heading(doc, "Data availability declaration")
    add_body_para(
        doc,
        "The StudentLife passive sensing dataset analyzed in this study is publicly available and duly cited in the manuscript. Experimental scripts and model evaluation workflows "
        "are available from the corresponding author upon reasonable request.",
        indent=False,
        space_after=4,
    )

    add_sub_heading(doc, "Funding")
    add_body_para(
        doc,
        "No specific grants or funding from public, commercial, or non-profit organizations were received for this research.",
        indent=False,
        space_after=4,
    )

    add_sub_heading(doc, "Declaration")
    add_body_para(
        doc,
        "The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.",
        indent=False,
        space_after=4,
    )

    add_sub_heading(doc, "Conflict of interest")
    add_body_para(
        doc,
        "The authors declare that there is no conflict of interest regarding the publication of this manuscript.",
        indent=False,
        space_after=6,
    )

    # REFERENCES (Matching MP668632.pdf [1] style)
    add_section_heading(doc, "REFERENCES")
    refs = [
        "Bello-Orgaz, G., et al., 2026. Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness. Biomedical Signal Processing and Control, Elsevier.",
        "Chen, L., et al., 2025. Mobile computing framework for machine learning-based stress detection. IEEE International Conference on Mobile Cloud Computing, Services, and Engineering (MobileCloud).",
        "Dubey, V., Jain, P., Tarwani, S., 2026. Deep learning for real-time stress detection using HRV data from wearable devices. In Data Processing and Networking, Lecture Notes in Networks and Systems, Vol. 1934.",
        "Garcia, M., et al., 2025. Contrastive pretraining for stress detection with multimodal wearable sensor data and surveys. Proceedings of Machine Learning Research, 287, 166–178.",
        "Gmelch, L., Keinert, M., Eskofier, B. M., Berking, M., 2025. Stress can be detected during emotion-evoking smartphone use: A pilot study using machine learning. Frontiers in Digital Health, 7, 1578917.",
        "Johnson, E., et al., 2026. Mental stress detection using physiological sensors and artificial intelligence: A review. Sensors, 26(5), 1616.",
        "Kim, D., et al., 2026. Multimodal wearable sensor-based stress detection: Machine learning pipeline with systematic feature selection and key biomarker insights. Biomedical Physics & Engineering Express.",
        "Lee, J., et al., 2026. Robust wearable stress detection using physiological feature engineering and subject-independent evaluation. IEEE SmartComp Companion.",
        "Nguyen, H., et al., 2025. Unobtrusive stress detection using wearables: Application and challenges in a university setting. Frontiers in Computer Science.",
        "Patel, K., et al., 2026. Stress detection using machine learning and deep learning techniques: A systematic review and meta-analysis. Archives of Computational Methods in Engineering, 33, 4183–4215.",
        "Perumalsamy, M., et al., 2026. AI-driven multi-model stress detection using physiological dynamics. EURASIP Journal on Advances in Signal Processing.",
        "Schreiber, P., Cinar, B., Mackert, L., Maleshkova, M., 2025. Stress detection from multimodal wearable sensor data. IEEE/ACM Conference Proceedings.",
        "Sharma, P., et al., 2025. Early detection of chronic stress using wearable devices: A machine learning approach with the WESAD database. IEEE Access / Springer.",
        "Singh, A., et al., 2025. Analyzing mental stress in Indian students through advanced machine learning and wearable technologies. Scientific Reports, 15, 20610.",
        "Taylor, R., et al., 2025. Extending stress detection reproducibility to consumer wearable devices. ACM UbiComp / IEEE PerCom.",
        "Xiang, J. Z., et al., 2025. A multi-modal deep learning approach for stress detection using physiological signals: Integrating time and frequency domain features. Frontiers in Physiology.",
    ]
    for idx, ref_txt in enumerate(refs, start=1):
        add_reference(doc, idx, ref_txt)

    out_docx = "23ISR060_Formatted_Paper.docx"
    doc.save(out_docx)
    print(f"Successfully generated {out_docx}")


if __name__ == "__main__":
    build_paper()
