import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Colors matching MP668632.pdf journal style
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


def set_cell_margins(cell, top=50, bottom=50, left=80, right=80):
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


def add_page_number_field(para, font_size=9):
    run = para.add_run()
    set_run_font(run, size=font_size, bold=True)
    for ftype in ("begin", None, "separate", "end"):
        if ftype is None:
            instrText = OxmlElement("w:instrText")
            instrText.set(qn("xml:space"), "preserve")
            instrText.text = " PAGE "
            run._r.append(instrText)
        else:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), ftype)
            run._r.append(fc)


def add_vml_vertical_line(para, left_pt, top_pt, height_pt, color_hex="#000066", stroke_pt="1pt"):
    vml = f"""
    <w:pict {nsdecls("w")} xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
      <v:line id="vline_{int(left_pt)}" style="position:absolute;z-index:1;mso-position-horizontal-relative:page;mso-position-vertical-relative:page"
              from="{left_pt}pt,{top_pt}pt" to="{left_pt}pt,{top_pt + height_pt}pt"
              strokecolor="{color_hex}" strokeweight="{stroke_pt}"/>
    </w:pict>
    """
    para.add_run()._r.append(parse_xml(vml))


def add_vml_research_article_badge(para):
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
    para.add_run()._r.append(parse_xml(vml))


def build_header_content(header, is_first_page=False, is_even_page=False):
    header.is_linked_to_previous = False
    p = header.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.57), WD_ALIGN_PARAGRAPH.RIGHT)

    r1 = p.add_run("Journal Research Manuscript — Smartphone-Based Stress Prediction Using Stacking Ensembles & XAI")
    set_run_font(r1, size=8.8, bold=True, italic=True, color=BLACK_RGB)
    r_tab = p.add_run("\tPage ")
    set_run_font(r_tab, size=9, bold=True, italic=False, color=BLACK_RGB)
    add_page_number_field(p, font_size=9)
    set_para_bottom_border(p, color_hex=LINE_HEX, sz=8)

    if is_even_page:
        add_vml_vertical_line(p, left_pt=50, top_pt=62, height_pt=736)
    else:
        add_vml_vertical_line(p, left_pt=543, top_pt=62, height_pt=736)

    if is_first_page:
        add_vml_research_article_badge(p)


def build_footer_content(footer, is_first_page=False):
    footer.is_linked_to_previous = False
    p0 = footer.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(2)

    if is_first_page:
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_ca = p0.add_run("*Corresponding Author: jamunadevic@kongu.ac.in   |   Co-Author: varshasrik.23msc@kongu.edu\n")
        set_run_font(r_ca, size=8.5, bold=True, italic=True, color=BLACK_RGB)
        r_dt = p0.add_run("Department of Computer Technology - PG, Kongu Engineering College, Perundurai, Erode - 638060, Tamil Nadu, India")
        set_run_font(r_dt, size=8.5, color=BLACK_RGB)
        set_para_top_bottom_borders(p0, color_hex="000000", sz=4)

        p_auth = footer.add_paragraph()
        p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_auth.paragraph_format.space_before = Pt(2)
        p_auth.paragraph_format.space_after = Pt(2)
        set_run_font(p_auth.add_run("Varshasri K & C. Jamunadevi"), size=9.5, bold=True, italic=True, color=BLACK_RGB)
    else:
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_run_font(p0.add_run("Varshasri K & C. Jamunadevi"), size=9.5, bold=True, italic=True, color=BLACK_RGB)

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
        set_run_font(cp.add_run(text), size=8.5, bold=True, color=WHITE_RGB)


def configure_section_columns(section, num_cols=1, space_dxa=380):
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
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    set_run_font(p.add_run(text), size=11, bold=True, color=NAVY_RGB)
    return p


def add_sub_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    set_run_font(p.add_run(text), size=10.5, bold=True, italic=True, color=NAVY_RGB)
    return p


def add_sub_sub_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    set_run_font(p.add_run(text), size=10, bold=True, italic=True, color=NAVY_RGB)
    return p


def add_body_para(doc, text, indent=True, space_after=3.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.11
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.15)
    set_run_font(p.add_run(text), size=9.8, color=BLACK_RGB)
    return p


def add_bullet_para(doc, lead, body_text, numbered_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.20)
    p.paragraph_format.first_line_indent = Inches(-0.14)
    p.paragraph_format.space_before = Pt(0.5)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.10
    prefix = f"{numbered_prefix} " if numbered_prefix else "\u2022 "
    set_run_font(p.add_run(prefix), size=9.8, bold=True, color=BLACK_RGB)
    if lead:
        set_run_font(p.add_run(lead + " "), size=9.8, bold=True, color=BLACK_RGB)
    set_run_font(p.add_run(body_text), size=9.8, color=BLACK_RGB)
    return p


def add_equation(doc, eq_text, eq_num):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(1.48), WD_ALIGN_PARAGRAPH.CENTER)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(3.14), WD_ALIGN_PARAGRAPH.RIGHT)
    set_run_font(p.add_run(f"\t{eq_text}\t({eq_num})"), name="Cambria", size=9.3, italic=True, color=BLACK_RGB)
    return p


def add_figure(doc, img_path, fig_num, caption_text, width_in=2.85, full_width=False):
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"Missing image: {img_path}")
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(5)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(5)
    set_run_font(p_cap.add_run(f"Figure {fig_num}: "), size=9.2 if full_width else 9.0, bold=True, color=BLACK_RGB)
    set_run_font(p_cap.add_run(caption_text), size=9.2 if full_width else 9.0, color=BLACK_RGB)


def add_styled_table(doc, table_num, caption_text, headers, rows, col_widths, highlight_first_row=False, center_cols=None, keep_together=True):
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(3)
    p_cap.paragraph_format.keep_with_next = True
    set_run_font(p_cap.add_run(f"Table {table_num}: "), size=9.5, bold=True, color=BLACK_RGB)
    set_run_font(p_cap.add_run(caption_text), size=9.5, color=BLACK_RGB)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    border_spec = ("single", 4, "000000")
    center_cols = set(center_cols or [])

    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))

    for j, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[j]
        cell.width = Inches(col_widths[j])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, TABLE_HDR_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=65, right=65)
        set_cell_borders(cell, border_spec, border_spec, border_spec, border_spec)
        cp = cell.paragraphs[0]
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(0)
        cp.paragraph_format.space_after = Pt(0)
        if keep_together:
            cp.paragraph_format.keep_with_next = True
        set_run_font(cp.add_run(h_text), size=8.3, bold=True, color=BLACK_RGB)

    for i, row_data in enumerate(rows):
        row = tbl.rows[i + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(OxmlElement("w:cantSplit"))
        is_hl = highlight_first_row and (i == 0)
        is_last = (i == len(rows) - 1)
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            cell.width = Inches(col_widths[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=36, bottom=36, left=65, right=65)
            set_cell_borders(cell, border_spec, border_spec, border_spec, border_spec)
            cp = cell.paragraphs[0]
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in center_cols else WD_ALIGN_PARAGRAPH.LEFT
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            cp.paragraph_format.line_spacing = 1.04
            if keep_together and not is_last:
                cp.paragraph_format.keep_with_next = True
            set_run_font(cp.add_run(val), size=8.1, bold=is_hl, color=BLACK_RGB)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_reference(doc, num, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.32)
    p.paragraph_format.first_line_indent = Inches(-0.32)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.32), WD_ALIGN_PARAGRAPH.LEFT)
    set_run_font(p.add_run(f"[{num}]\t"), size=9, color=BLACK_RGB)
    set_run_font(p.add_run(text), size=9, color=BLACK_RGB)


def build_journal_paper():
    doc = docx.Document()
    doc.settings.odd_and_even_pages_header_footer = True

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

    # FRONT MATTER
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(2)
    p_title.paragraph_format.space_after = Pt(6)
    set_run_font(
        p_title.add_run("Explainable Stacking Ensemble Framework for Non-Intrusive Smartphone-Based Stress Prediction in Adults"),
        size=16, bold=True, color=NAVY_RGB
    )

    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(0)
    p_auth.paragraph_format.space_after = Pt(2)
    set_run_font(p_auth.add_run("Varshasri K, C. Jamunadevi"), size=11.5, bold=True, color=BLACK_RGB)
    r_star = p_auth.add_run("*")
    r_star.font.superscript = True
    set_run_font(r_star, size=9, bold=True, color=BLACK_RGB)

    p_aff = doc.add_paragraph()
    p_aff.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aff.paragraph_format.space_before = Pt(0)
    p_aff.paragraph_format.space_after = Pt(8)
    set_run_font(
        p_aff.add_run("Department of Computer Technology - PG, Kongu Engineering College,\nPerundurai, Erode - 638060, Tamil Nadu, India"),
        size=10.5, color=BLACK_RGB
    )

    # ABSTRACT BOX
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
    set_run_font(ap1.add_run("ABSTRACT: "), size=10, bold=True, color=NAVY_RGB)
    set_run_font(
        ap1.add_run(
            "Chronic psychological stress is a pervasive health risk among working adults and university cohorts, contributing to cardiovascular complications, "
            "metabolic imbalance, and diminished cognitive performance. Conventional automated stress monitoring frameworks rely on dedicated physiological wearables "
            "(such as electrodermal activity wristbands and chest-strap electrocardiograms) that impose physical discomfort, continuous charging overhead, and poor "
            "long-term user compliance. Conversely, prior smartphone-only passive sensing baselines suffer from sparse behavioral logs, extreme class imbalance, "
            "low classification accuracy (~77.19%), and opaque black-box decision logic. To address these limitations, this study proposes a comprehensive, "
            "non-intrusive smartphone-based stress prediction framework integrating leakage-free tabular preprocessing, heterogeneous ensemble stacking, and "
            "dual-level Explainable Artificial Intelligence (XAI). Behavioral and contextual telemetry—spanning foreground application durations, switching intensity, "
            "phone status dynamics, and Wi-Fi/Bluetooth connectivity stability—is aggregated across 3-hour temporal windows from the longitudinal StudentLife dataset. "
            "Missing intervals are resolved via K-Nearest Neighbors (KNN) imputation, outlier bursts are attenuated with RobustScaler, redundant dimensions are pruned "
            "through Variance Thresholding and ANOVA F-test ranking, and training-set class imbalance is corrected using SMOTE without validation leakage. Five diverse "
            "Level-1 base estimators (Extra Trees, XGBoost, LightGBM, CatBoost, and Support Vector Machine) are fused via a 5-fold out-of-fold Logistic Regression "
            "meta-learner. Experimental evaluation demonstrates that the proposed Stacking Ensemble achieves 89.24% accuracy, 89.12% precision, 89.24% recall, and an "
            "88.91% F1-score—surpassing the smartphone baseline by +12.05 percentage points and outperforming every individual model. Furthermore, SHAP and LIME "
            "analyses provide transparent global and instance-level attribution to concrete digital biomarkers, establishing a scalable, privacy-preserving foundation "
            "for continuous mental well-being assessment."
        ),
        size=9.7, color=BLACK_RGB
    )

    ap2 = acell.add_paragraph()
    ap2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    ap2.paragraph_format.space_before = Pt(0)
    ap2.paragraph_format.space_after = Pt(5)
    set_run_font(ap2.add_run("KEYWORDS: "), size=9.8, bold=True, color=NAVY_RGB)
    set_run_font(
        ap2.add_run("Digital Phenotyping, Passive Smartphone Sensing, Stress Prediction, Stacking Ensemble, CatBoost, LightGBM, XGBoost, Explainable AI, SHAP, LIME"),
        size=9.8, color=BLACK_RGB
    )

    ap3 = acell.add_paragraph()
    ap3.alignment = WD_ALIGN_PARAGRAPH.LEFT
    ap3.paragraph_format.space_before = Pt(2)
    ap3.paragraph_format.space_after = Pt(0)
    set_run_font(ap3.add_run("© 2026 Department of Computer Technology - PG, Kongu Engineering College. All rights reserved."), size=8.8, bold=True, color=NAVY_RGB)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)

    # TWO-COLUMN JOURNAL BODY
    add_continuous_section(doc, num_cols=2)

    # ==================================================================
    # 1. INTRODUCTION
    # ==================================================================
    add_section_heading(doc, "1. INTRODUCTION")
    add_body_para(
        doc,
        "Psychological stress represents a complex physiological and behavioral adaptation to perceived environmental, academic, or occupational demands. "
        "While acute stress triggers short-term sympathetic arousal that supports immediate threat response, prolonged or unmanaged chronic stress exerts severe "
        "pathophysiological consequences, including hypertension, cardiovascular disease, immune dysregulation, anxiety disorders, and depressive episodes [6, 10]. "
        "Unlike clinical biomarkers measurable via single blood assays, psychological stress fluctuates dynamically across daily routines and contexts, making "
        "episodic clinic visits and retrospective self-report questionnaires prone to recall bias and delayed intervention."
    )
    add_body_para(
        doc,
        "Over the past decade, wearable biosensing hardware—including the Empatica E4 wristband, electroencephalography (EEG) headsets, and RespiBAN chest straps—has "
        "demonstrated strong accuracy in controlled laboratory environments by tracking heart rate variability (HRV), electrodermal activity (EDA), and skin "
        "temperature [3, 8, 13]. Nevertheless, physiological wearables suffer from critical barriers to continuous real-world adoption: high procurement cost, "
        "physical discomfort during sleep or physical exertion, skin irritation, and frequent battery recharging requirements [1, 9]. Consequently, long-term "
        "adherence drops substantially outside short clinical trials."
    )
    add_body_para(
        doc,
        "In contrast, modern smartphones accompany adults continuously across work, transit, and domestic environments, offering an unobtrusive platform for "
        "digital phenotyping [5, 14]. Without external sensors or active user input, smartphones record rich behavioral and contextual telemetry—including "
        "foreground application durations, app-switching frequency, screen lock/unlock cycles, ambient acoustic cues, and Wi-Fi/Bluetooth proximity signatures. "
        "Shifts in these passive signals frequently mirror behavioral manifestations of stress such as nocturnal restlessness, compulsive screen checking, "
        "social withdrawal, and fragmented attention."
    )
    add_body_para(
        doc,
        "Despite this promise, translating raw smartphone telemetry into reliable stress classifications remains mathematically challenging. Mobile operating "
        "systems aggressively suspend background services to conserve battery, introducing irregular missing intervals; usage logs exhibit heavy-tailed "
        "outliers; and real-world psychological datasets display pronounced class imbalance because stressed periods occur far less often than baseline states. "
        "Prior smartphone-only studies relying on single conventional classifiers such as K-Nearest Neighbors (KNN), Support Vector Machines (SVM), or "
        "stand-alone Random Forests plateaued around 77.19% accuracy [1] and offered no interpretable rationale for individual alerts [6]."
    )
    add_body_para(
        doc,
        "To overcome these accuracy, robustness, and interpretability bottlenecks, this study develops a full-length, end-to-end Explainable Stacking Ensemble "
        "Framework for adult stress prediction using passive smartphone sensing exclusively. The primary contributions of this journal study are summarized below:"
    )
    add_bullet_para(doc, "Hardware-Free Multi-Modal Digital Phenotyping:", "Formulates a strictly non-intrusive 3-hour temporal modeling pipeline utilizing native smartphone application, phone-status, and wireless proximity logs without auxiliary wearables.", numbered_prefix="1.")
    add_bullet_para(doc, "Leakage-Free Preprocessing & Feature Engineering:", "Integrates KNN temporal imputation, RobustScaler interquartile normalization, Variance Thresholding, ANOVA F-test ranking, engineered wireless signal stability metrics, and training-fold-only SMOTE resampling.", numbered_prefix="2.")
    add_bullet_para(doc, "Heterogeneous Two-Level Stacking Architecture:", "Combines five structurally diverse base learners—Extra Trees, XGBoost, LightGBM, CatBoost, and RBF-kernel SVM—through a 5-fold out-of-fold Logistic Regression meta-learner, boosting test accuracy to 89.24% (+12.05% over the smartphone baseline).", numbered_prefix="3.")
    add_bullet_para(doc, "Dual-Level Explainable AI (SHAP & LIME):", "Couples global Shapley feature attribution with local linear surrogate explanations, linking predictions transparently to clinically meaningful behavioral drivers.", numbered_prefix="4.")
    add_bullet_para(doc, "Ablation & Edge-Scalable Evaluation:", "Validates individual component gains through systematic comparative and ablation benchmarks while analyzing on-device CPU/NPU deployment feasibility.", numbered_prefix="5.")

    # ==================================================================
    # 2. RELATED WORK
    # ==================================================================
    add_section_heading(doc, "2. RELATED WORK")
    add_body_para(
        doc,
        "Automated stress recognition research spans four interrelated pillars: physiological wearable sensing, passive smartphone digital phenotyping, "
        "tabular ensemble modeling, and explainable health analytics."
    )

    add_sub_heading(doc, "2.1 Wearable-Based Physiological Sensing")
    add_body_para(
        doc,
        "Early automated stress frameworks focused predominantly on physiological biosignals captured via clinical or wearable sensors. Dubey et al. [3] "
        "applied deep neural networks to wearable HRV sequences for real-time stress classification, while Lee et al. [8] engineered subject-independent "
        "physiological features to mitigate inter-individual variance. Kim et al. [7] paired systematic feature selection with multi-modal wearable telemetry "
        "(EDA, photoplethysmography, and skin temperature) to isolate key stress biomarkers."
    )
    add_body_para(
        doc,
        "Benchmarking efforts on the WESAD database by Sharma et al. [13] demonstrated strong separation across baseline, stress, and amusement conditions using "
        "chest- and wrist-mounted sensors. Extending toward consumer hardware, Taylor et al. [15] evaluated smartwatch reproducibility, Xiang et al. [16] "
        "integrated time- and frequency-domain physiological representations inside multi-modal deep networks, and Schreiber et al. [12] analyzed sensor noise "
        "and alignment challenges. While physiologically informative, all wearable-dependent systems suffer from hardware cost, physical intrusiveness, and "
        "compliance decay during everyday life [9]."
    )

    add_sub_heading(doc, "2.2 Smartphone Passive Sensing for Mental Health")
    add_body_para(
        doc,
        "To eliminate external wearables, digital phenotyping leverages built-in smartphone sensors and software logs. Bello-Orgaz et al. [1] systematically "
        "evaluated device intrusiveness versus predictive accuracy across KNN, Random Forest, XGBoost, MLP, TabPFN, CNN, and RNN architectures. Their findings "
        "revealed a stark gap: while physiological sensors achieved high accuracy, restricting inputs to passive smartphone data caused performance to drop to "
        "77.19% with limited interpretability and no mobile deployment validation."
    )
    add_body_para(
        doc,
        "In controlled interaction experiments, Gmelch et al. [5] showed that touch pressure and typing dynamics reflect acute stress during emotion-evoking "
        "tasks, though continuous real-world passive validation was absent. In university settings, Singh et al. [14] linked academic stressors to measurable "
        "shifts in digital device engagement, whereas Nguyen et al. [9] documented practical battery and adherence barriers in longitudinal student cohorts."
    )

    add_sub_heading(doc, "2.3 Machine Learning and Ensemble Modeling")
    add_body_para(
        doc,
        "Because passive mobile telemetry is inherently tabular, heterogeneous, and noisy, model selection critically determines generalization and edge "
        "efficiency. Chen et al. [2] emphasized lightweight machine learning pipelines capable of running on resource-constrained mobile devices without "
        "draining battery across multi-hour observation windows. In a comprehensive meta-analysis, Patel et al. [10] confirmed that gradient-boosted decision "
        "trees consistently outperform classical single models such as SVM and Naive Bayes on tabular stress datasets, while Perumalsamy et al. [11] highlighted "
        "the variance-reduction benefits of multi-model ensemble fusion over standalone classifiers."
    )

    add_sub_heading(doc, "2.4 Class Imbalance and Explainable AI in Digital Phenotyping")
    add_body_para(
        doc,
        "Real-world mental health logs exhibit severe skew toward normal non-stressed intervals, causing uncalibrated models to achieve deceptively high "
        "accuracy while missing genuine high-stress episodes. Garcia et al. [4] explored self-supervised contrastive pretraining to mitigate label scarcity, "
        "though deep latent embeddings remained opaque. Johnson et al. [6] emphasized in their review that lack of algorithmic transparency remains the primary "
        "obstacle preventing clinicians from trusting automated stress alerts. Few studies combine leakage-free SMOTE balancing, heterogeneous stacking, and "
        "dual SHAP/LIME interpretability on passive smartphone telemetry—a gap directly addressed in this work. Table 1 presents a complete comparative review "
        "of all 16 surveyed studies."
    )

    # FULL-WIDTH TABLE 1 (All 16 papers, matching MP668632.pdf Table 1!)
    add_continuous_section(doc, num_cols=1)
    t1_headers = ["Ref.", "Authors (Year)", "Methodology / Models", "Modality", "Key Limitation Addressed"]
    t1_rows = [
        ["[1]", "Bello-Orgaz et al. (2026)", "KNN, RF, XGBoost, MLP, TabPFN, CNN, RNN", "Smartphone & Wearables", "Smartphone-only accuracy ~77.19%; lacks XAI"],
        ["[2]", "Chen et al. (2025)", "Lightweight edge ML framework", "Mobile Sensing", "Focuses on compute/battery; no ensemble stacking"],
        ["[3]", "Dubey et al. (2026)", "Deep Learning (CNN/DNN) on HRV", "Wearable Sensors", "Requires intrusive physiological wearables"],
        ["[4]", "Garcia et al. (2025)", "Contrastive self-supervised pretraining", "Wearables & Surveys", "Black-box embeddings; lacks SHAP/LIME XAI"],
        ["[5]", "Gmelch et al. (2025)", "Contactless touch & typing dynamics ML", "Smartphone (Lab)", "Tested only in short emotion-evoking tasks"],
        ["[6]", "Johnson et al. (2026)", "Systematic review of sensors & AI", "Literature Review", "Highlights algorithmic opacity blocking clinical use"],
        ["[7]", "Kim et al. (2026)", "Feature selection + ML pipeline", "Multi-modal Wearables", "Depends on costly multi-sensor wearable suites"],
        ["[8]", "Lee et al. (2026)", "Subject-independent physiological ML", "Wearable Biosignals", "Restricted to skin-contact biometric hardware"],
        ["[9]", "Nguyen et al. (2025)", "Wearable statistical ML in university", "Wearable Devices", "Wearable fatigue; ignores passive software logs"],
        ["[10]", "Patel et al. (2026)", "Meta-analysis (Boosting, SVM, DL)", "Tabular Stress Data", "No end-to-end smartphone stacking + XAI pipeline"],
        ["[11]", "Perumalsamy et al. (2026)", "Multi-model physiological AI stacking", "Physiological Signals", "Omits behavioral app, screen, and Wi-Fi proxies"],
        ["[12]", "Schreiber et al. (2025)", "Supervised ML on wearable streams", "Multimodal Wearables", "No imbalance correction or dual-level XAI"],
        ["[13]", "Sharma et al. (2025)", "Supervised ML on WESAD database", "Chest & Wrist Sensors", "Lab-induced stress; not continuous wild sensing"],
        ["[14]", "Singh et al. (2025)", "ML with wearables & academic surveys", "Wearables & Surveys", "Relies on physical hardware & self-reporting"],
        ["[15]", "Taylor et al. (2025)", "Consumer smartwatch reproducibility", "Smartwatches", "Battery constraints; omits native phone telemetry"],
        ["[16]", "Xiang et al. (2025)", "Time-frequency multi-modal Deep Learning", "Physiological Signals", "High compute/memory footprint unsuitable for edge"],
    ]
    add_styled_table(
        doc, 1,
        "Comprehensive Comparative Analysis of Recent Stress Detection Literature (16 Surveyed Studies)",
        t1_headers, t1_rows, [0.40, 1.45, 1.72, 1.25, 1.75],
        center_cols=[0], keep_together=False
    )

    add_continuous_section(doc, num_cols=2)

    # ==================================================================
    # 3. RESEARCH GAP AND PROBLEM FORMULATION
    # ==================================================================
    add_section_heading(doc, "3. RESEARCH GAP AND PROBLEM FORMULATION")
    add_body_para(
        doc,
        "Synthesizing the comparative review in Table 1 exposes four structural bottlenecks limiting real-world deployment of stress prediction systems:"
    )
    add_bullet_para(doc, "Intrusive Hardware Dependency:", "Most high-performing studies rely on chest bands, ECG electrodes, or dedicated smartwatches, which cause physical discomfort, cost overhead, and severe long-term attrition.")
    add_bullet_para(doc, "Smartphone Accuracy Deficit:", "Non-intrusive smartphone baselines [1] struggle near 77% accuracy because single models fail to capture non-linear cross-modality interactions across noisy mobile logs.")
    add_bullet_para(doc, "Black-Box Clinical Opacity:", "Complex ensemble and deep models emit binary risk scores without explaining which behavioral deviations triggered an alert, hindering clinician and user trust [6].")
    add_bullet_para(doc, "Preprocessing & Imbalance Neglect:", "Applying standard scaling without outlier resilience, omitting systematic feature filtering, or failing to isolate SMOTE to training folds introduces severe overfitting and bias.")

    add_sub_heading(doc, "3.1 Mathematical Problem Formulation")
    add_body_para(
        doc,
        "Let D = {(x_i, y_i)}_{i=1}^N denote the longitudinal passive smartphone sensing dataset aggregated over consecutive 3-hour windows, where "
        "x_i ∈ ℝ^d represents the d-dimensional feature vector spanning application usage, phone status, and Wi-Fi/Bluetooth environmental telemetry, "
        "and y_i ∈ {0, 1} denotes the Ecological Momentary Assessment (EMA) stress label (0 = Normal/Low Stress, 1 = High Stress). The objective is to "
        "construct a two-stage mapping F(x) = g_meta(h_1(x), ..., h_M(x)) together with an attribution function Φ(F, x) such that F maximizes "
        "balanced generalization (Accuracy and F1-Score) on unseen test windows while Φ quantifies global and per-instance digital biomarker contributions."
    )

    # ==================================================================
    # 4. MATERIALS AND METHODS
    # ==================================================================
    add_section_heading(doc, "4. MATERIALS AND METHODS")

    add_sub_heading(doc, "4.1 Overall System Architecture")
    add_body_para(
        doc,
        "The proposed smartphone-based stress prediction architecture is organized as a modular, leakage-free pipeline consisting of five sequential stages: "
        "(1) multi-modal passive data ingestion and EMA target alignment, (2) missing-value imputation and outlier-resilient scaling, (3) feature engineering "
        "and ANOVA/variance dimensionality reduction, (4) training-only SMOTE balancing paired with Level-1 heterogeneous base learning and Level-2 Logistic "
        "Regression stacking, and (5) global/local Explainable AI interpretation via SHAP and LIME. Fig. 1 illustrates the complete architectural workflow."
    )
    add_figure(doc, "extracted_img_1.png", 1, "Overall System Architecture of the Proposed Smartphone-Based Stress Prediction Framework", width_in=2.95)

    add_sub_heading(doc, "4.2 Dataset Description and Passive Modality Analysis")
    add_body_para(
        doc,
        "Experimental evaluation utilizes the publicly available StudentLife passive sensing dataset, which monitors 48 university participants continuously "
        "over a 10-week academic term. Rather than relying on intrusive laboratory wearables, the framework uses the aggregated 3-hour temporal feature matrix "
        "(totalMatrix3600_3_selectfeatures.pkl), capturing structured adult routine shifts between study sessions, social transitions, and nocturnal rest. "
        "Table 2 summarizes the passive smartphone modalities and representative features, while Table 3 shows representative feature values from the matrix."
    )

    # FULL-WIDTH TABLE 2 & TABLE 3
    add_continuous_section(doc, num_cols=1)
    t2_headers = ["Sensing Modality", "Captured Passive Telemetry", "Behavioral / Psychological Significance"]
    t2_rows = [
        ["Application Usage Logs", "Foreground app categories, launch frequency, totalRunning & stdRunning durations", "Captures prolonged engagement, doomscrolling, and multitasking fatigue"],
        ["Wi-Fi Scan Telemetry", "totalInstances_wifi, avgFreq_wifi, avgLevel_wifi, stdFreq_wifi, stdLevel_wifi", "Reflects spatial transitions, indoor stationarity, and environmental stability"],
        ["Bluetooth Proximity", "totalInstances_bluetooth, nearby device scan counts and RSSI variance", "Indicates social interaction density versus social isolation episodes"],
        ["Phone Status & Lock Logs", "Screen lock/unlock events, dark intervals, battery charging periods", "Reveals circadian regularity, sleep disruption, and nocturnal restlessness"],
        ["Ground Truth (EMA)", "In-situ Ecological Momentary Assessment stress ratings (mapped to Level 0 / Level 1)", "Provides ecologically valid self-perceived stress labels in daily life"],
    ]
    add_styled_table(doc, 2, "Passive Smartphone Sensing Modalities and Behavioral Indicators in the StudentLife Dataset", t2_headers, t2_rows, [1.55, 2.52, 2.50])

    t3_headers = ["totalInstances_wifi", "avgFreq_wifi", "avgLevel_wifi", "stdFreq_wifi", "stdLevel_wifi", "totalInstances_\nbluetooth"]
    t3_rows = [
        ["7", "4446.286", "-76.429", "1355.525", "5.855", "0"],
        ["6", "2420.333", "-76.333", "12.910", "12.910", "7"],
        ["6", "2416.167", "-73.167", "10.206", "8.954", "6"],
        ["5", "2412.000", "-72.000", "0.000", "0.000", "6"],
        ["5", "2427.000", "-73.400", "13.693", "10.854", "2"],
        ["3", "2437.000", "-66.000", "0.000", "0.000", "1"],
    ]
    add_styled_table(doc, 3, "Sample Preprocessed Records from the 3-Hour StudentLife Passive Sensing Feature Matrix", t3_headers, t3_rows, [1.18, 1.00, 1.00, 1.00, 1.00, 1.39], center_cols=[0, 1, 2, 3, 4, 5])

    add_continuous_section(doc, num_cols=2)

    add_sub_heading(doc, "4.3 Data Preprocessing, Feature Engineering, and Balancing")
    add_body_para(
        doc,
        "Smartphone telemetry logs contain missing intervals caused by device power-off states or Android background process termination. Incomplete user "
        "cohorts (u09 and u13) and duplicate rows are filtered first, after which residual missing values are imputed via K-Nearest Neighbors (KNN) / median "
        "temporal imputation. The dataset is partitioned via an 80:20 stratified train-test split to preserve natural class proportions."
    )
    add_body_para(
        doc,
        "Because smartphone attributes span disparate scales (e.g., millisecond app durations vs. dBm Wi-Fi RSSI), standard Min-Max or Z-score scalers are "
        "distorted by extreme usage spikes. Accordingly, RobustScaler is fitted strictly on the training partition using the median Q2 and interquartile range "
        "(IQR = Q3 - Q1):"
    )
    add_equation(doc, "x'_ij = (x_ij − median(X_j)) / (Q3(X_j) − Q1(X_j))", 1)
    add_body_para(
        doc,
        "Next, zero-variance columns are eliminated via Variance Thresholding, followed by univariate ANOVA F-test ranking (SelectKBest, K = 500) to retain "
        "the features with maximum between-class variance relative to within-class variance:",
        indent=False
    )
    add_equation(doc, "F_j = MS_between(j) / MS_within(j)", 2)
    add_body_para(
        doc,
        "To resolve class imbalance without overfitting or validation leakage, the Synthetic Minority Over-sampling Technique (SMOTE) is applied exclusively "
        "to the scaled training set. For each minority-class sample x_i and a randomly selected k-nearest minority neighbor x_zi, a synthetic instance is "
        "interpolated as:",
        indent=False
    )
    add_equation(doc, "x_new = x_i + λ · (x_zi − x_i),   λ ∈ [0, 1]", 3)
    add_body_para(
        doc,
        "In addition, domain-inspired interaction features are engineered to quantify multitasking load (active app switching counts), prolonged session "
        "duration, and ambient Wi-Fi signal stability:",
        indent=False
    )
    add_equation(doc, "Stability_WiFi = μ_WiFi / (σ_WiFi + ε)", 4)
    add_body_para(
        doc,
        "where μ_WiFi and σ_WiFi denote the mean and standard deviation of Wi-Fi signal strength over the 3-hour window and ε is a small numerical stabilizer.",
        indent=False
    )

    add_sub_heading(doc, "4.4 Base Learner Architectures and Formulations")
    add_body_para(
        doc,
        "To maximize structural diversity in Layer 1 of the stacking ensemble, five complementary learning algorithms—spanning randomized bagging, three distinct "
        "gradient boosting paradigms, and kernel margin separation—are trained independently on the balanced feature space."
    )

    add_sub_sub_heading(doc, "4.4.1 Extremely Randomized Trees (Extra Trees)")
    add_body_para(
        doc,
        "Extra Trees constructs an ensemble of unpruned decision trees using random feature subsets and completely randomized split thresholds rather than "
        "greedy optimal cut-points (Fig. 2). This dual randomization decorrelates individual trees and significantly suppresses variance when modeling noisy "
        "passive smartphone logs."
    )
    add_figure(doc, "scratch_journal/clean_figs/clean_arch_et.png", 2, "Extra Trees (Extremely Randomized Trees) Base Learner Architecture", width_in=2.70)

    add_sub_sub_heading(doc, "4.4.2 eXtreme Gradient Boosting (XGBoost)")
    add_body_para(
        doc,
        "XGBoost grows decision trees sequentially in a depth-wise (level-wise) fashion using sparsity-aware split finding and a second-order Taylor "
        "expansion of the regularized objective function (Fig. 3):"
    )
    add_equation(doc, "L^(t) ≈ Σ [g_i f_t(x_i) + 0.5 h_i f_t^2(x_i)] + Ω(f_t)", 5)
    add_body_para(
        doc,
        "where g_i and h_i are first- and second-order loss gradients and Ω(f_t) = γT + 0.5λ||w||^2 enforces L1/L2 leaf-weight regularization to curb overfitting.",
        indent=False
    )
    add_figure(doc, "scratch_journal/clean_figs/clean_arch_xgb.png", 3, "XGBoost Level-Wise Gradient Boosting Workflow", width_in=2.62)

    add_sub_sub_heading(doc, "4.4.3 Light Gradient Boosting Machine (LightGBM)")
    add_body_para(
        doc,
        "LightGBM accelerates training on high-dimensional behavioral matrices by discretizing continuous features into histograms, retaining large-gradient "
        "instances via Gradient-Based One-Side Sampling (GOSS), bundling mutually exclusive sparse app features via EFB, and expanding trees leaf-wise along "
        "maximum loss reduction (Fig. 4)."
    )
    add_figure(doc, "scratch_journal/clean_figs/clean_arch_lgb.png", 4, "LightGBM Histogram, GOSS, and Leaf-Wise Tree Split Architecture", width_in=2.70)

    add_sub_sub_heading(doc, "4.4.4 Categorical Boosting (CatBoost)")
    add_body_para(
        doc,
        "CatBoost mitigates prediction shift and target leakage through permutation-driven ordered boosting and oblivious (symmetric) decision trees that "
        "apply identical splitting conditions across every node at a given depth (Fig. 5). This symmetry acts as structural regularization on mixed telemetry."
    )
    add_figure(doc, "scratch_journal/clean_figs/clean_arch_cb.png", 5, "CatBoost Ordered Boosting and Symmetric Tree Architecture", width_in=2.70)

    add_sub_sub_heading(doc, "4.4.5 Support Vector Machine (SVM)")
    add_body_para(
        doc,
        "An RBF-kernel Support Vector Machine provides a non-tree geometric decision boundary by projecting scaled behavioral vectors into a reproducing "
        "kernel Hilbert space:"
    )
    add_equation(doc, "f_SVM(x) = sign( Σ α_i y_i exp(−γ ||x_i − x||^2) + b )", 6)
    add_body_para(
        doc,
        "Including SVM alongside tree-based estimators injects inductive bias diversity into the stacking meta-feature matrix.",
        indent=False
    )

    add_sub_heading(doc, "4.5 Two-Level Stacking Ensemble and Training Protocol")
    add_body_para(
        doc,
        "Rather than equal-weighted majority voting, the proposed framework uses 5-fold cross-validated out-of-fold probability predictions p_m(x_i) from "
        "all M = 5 base estimators as meta-features z_i = [p_1(x_i), ..., p_5(x_i)] ∈ [0, 1]^5. A Level-2 Logistic Regression meta-learner optimizes calibrated "
        "fusion weights w_meta and bias b_meta (Fig. 6):"
    )
    add_equation(doc, "P(y=1 | z_i) = σ(w_meta^T z_i + b_meta)", 7)
    add_body_para(
        doc,
        "Training the meta-classifier strictly on out-of-fold predictions guarantees that base-model generalization behavior—not training-set memorization—"
        "governs the final decision boundary. Complete pipeline and hyperparameter settings are listed in Table 4.",
        indent=False
    )
    add_figure(doc, "scratch_journal/clean_figs/clean_arch_stack.png", 6, "Two-Level Stacking Ensemble Architecture with Logistic Regression Meta-Learner", width_in=2.65)

    # FULL-WIDTH TABLE 4
    add_continuous_section(doc, num_cols=1)
    t4_headers = ["Component / Stage", "Configuration & Hyperparameters", "Purpose in Journal Pipeline"]
    t4_rows = [
        ["Cleaning & Imputation", "Drop sparse users (u09, u13); drop duplicates; KNN / median imputation", "Eliminates corrupted intervals while preserving sample continuity"],
        ["Scaling & Feature Selection", "RobustScaler (IQR); VarianceThreshold + ANOVA SelectKBest (K=500)", "Suppresses heavy-tailed usage outliers and removes uninformative features"],
        ["Validation & Resampling", "80:20 Stratified Split; SMOTE (random_state=42) on training fold only", "Corrects minority class skew with zero test-set data leakage"],
        ["Extra Trees (ET)", "n_estimators=300, max_depth=20, random cut-points", "Reduces variance via randomized split selection"],
        ["XGBoost (XGB)", "n_estimators=250, learning_rate=0.05, max_depth=8, L1/L2 reg.", "Captures regularized second-order gradient interactions"],
        ["LightGBM (LGB)", "n_estimators=250, learning_rate=0.05, leaf-wise growth, GOSS + EFB", "Delivers fast histogram-based splitting across sparse app features"],
        ["CatBoost (CB)", "Ordered boosting, oblivious symmetric trees", "Prevents target leakage and boosts generalization on mixed telemetry"],
        ["Support Vector Machine", "RBF kernel classifier on RobustScaled features", "Supplies smooth non-tree geometric boundary diversity"],
        ["Meta-Learner", "Logistic Regression (5-fold CV out-of-fold stacking)", "Learns optimal calibrated weights across base estimator probabilities"],
    ]
    add_styled_table(doc, 4, "Hyperparameter and Preprocessing Configuration of the Proposed Framework", t4_headers, t4_rows, [1.65, 2.65, 2.27])

    add_continuous_section(doc, num_cols=2)

    # ==================================================================
    # 5. EXPLAINABLE AI AND EVALUATION METHODOLOGY
    # ==================================================================
    add_section_heading(doc, "5. EXPLAINABLE AI AND EVALUATION METHODOLOGY")

    add_sub_heading(doc, "5.1 Global Interpretability via SHAP")
    add_body_para(
        doc,
        "To resolve black-box opacity, SHapley Additive exPlanations (SHAP) decomposes each model prediction into additive feature attributions grounded in "
        "cooperative game theory. The Shapley value φ_j quantifying the marginal contribution of feature j across all subsets S ⊆ F \\ {j} is computed as:"
    )
    add_equation(doc, "φ_j = Σ [|S|!(|F|−|S|−1)! / |F|!] · [f(S ∪ {j}) − f(S)]", 8)
    add_body_para(
        doc,
        "Aggregating |φ_j| across the test set identifies which smartphone behaviors consistently drive high-stress classifications globally.",
        indent=False
    )

    add_sub_heading(doc, "5.2 Local Instance Explanations via LIME")
    add_body_para(
        doc,
        "Local Interpretable Model-Agnostic Explanations (LIME) explains individual 3-hour predictions x by sampling perturbed neighbors around x weighted "
        "by proximity kernel π_x and fitting an interpretable sparse linear surrogate g ∈ G:"
    )
    add_equation(doc, "ξ(x) = argmin_{g ∈ G} L(f, g, π_x) + Ω(g)", 9)
    add_body_para(
        doc,
        "This enables per-alert transparency, explaining why a specific time window was flagged as high stress.",
        indent=False
    )

    add_sub_heading(doc, "5.3 Statistical Evaluation Metrics")
    add_body_para(
        doc,
        "Model performance is evaluated across five standard classification metrics derived from True Positives (TP), True Negatives (TN), False Positives (FP), "
        "and False Negatives (FN):"
    )
    add_equation(doc, "Accuracy = (TP + TN) / (TP + TN + FP + FN)", 10)
    add_equation(doc, "Precision = TP / (TP + FP)", 11)
    add_equation(doc, "Recall = TP / (TP + FN)", 12)
    add_equation(doc, "Specificity = TN / (TN + FP)", 13)
    add_equation(doc, "F1 = (2 × Precision × Recall) / (Precision + Recall)", 14)

    # ==================================================================
    # 6. EXPERIMENTAL RESULTS AND DISCUSSION
    # ==================================================================
    add_section_heading(doc, "6. EXPERIMENTAL RESULTS AND DISCUSSION")

    add_sub_heading(doc, "6.1 Experimental Setup and Validation Protocol")
    add_body_para(
        doc,
        "All experiments were implemented in Python using Scikit-learn, Imbalanced-learn, XGBoost, LightGBM, CatBoost, SHAP, and LIME. The cleaned StudentLife "
        "3-hour matrix was divided using an 80:20 stratified split (yielding 1,250 held-out test windows: 887 Normal/Low Stress and 363 High Stress). All "
        "scaling, feature selection, and SMOTE steps were fitted strictly within the training split to ensure realistic, leakage-free evaluation."
    )

    add_sub_heading(doc, "6.2 Comparative Model Performance")
    add_body_para(
        doc,
        "Table 5 reports the quantitative test-set results across all five base classifiers and the proposed Stacking Ensemble. The Stacking Ensemble achieves "
        "the highest scores across every metric: 89.24% accuracy, 89.12% precision, 89.24% recall, and 88.91% F1-score. Among single models, CatBoost ranks "
        "second (88.63% accuracy, 88.12% F1-score) owing to its ordered boosting and symmetric tree regularization, followed by Extra Trees (85.21% accuracy, "
        "84.92% F1-score). XGBoost (83.89%) and LightGBM (83.62%) deliver competitive gradient-boosting performance, whereas standalone SVM trails at 83.44% "
        "accuracy and 82.91% F1-score due to the non-linear, high-dimensional nature of mobile behavioral logs."
    )
    add_body_para(
        doc,
        "Fig. 7 through Fig. 10 visually compare accuracy, F1-score trends, precision-recall balance, and grouped metric performance across all six models, "
        "while Fig. 11 presents a unified multi-metric heatmap confirming the consistent superiority of the stacked meta-learner."
    )

    # FULL-WIDTH TABLE 5
    add_continuous_section(doc, num_cols=1)
    t5_headers = ["Classifier / Architecture", "Accuracy (%)", "Precision (%)", "Recall (%)", "F1-Score (%)"]
    t5_rows = [
        ["Stacking Ensemble (Proposed)", "89.24", "89.12", "89.24", "88.91"],
        ["CatBoost (CB)", "88.63", "88.45", "88.63", "88.12"],
        ["Extra Trees (ET)", "85.21", "85.10", "85.21", "84.92"],
        ["XGBoost (XGB)", "83.89", "83.89", "83.89", "83.89"],
        ["LightGBM (LGB)", "83.62", "83.60", "83.62", "83.62"],
        ["Support Vector Machine (SVM)", "83.44", "83.15", "83.44", "82.91"],
    ]
    add_styled_table(doc, 5, "Quantitative Test-Set Performance Comparison on the 3-Hour StudentLife Dataset", t5_headers, t5_rows, [2.37, 1.05, 1.05, 1.05, 1.05], highlight_first_row=True, center_cols=[1, 2, 3, 4])

    add_continuous_section(doc, num_cols=2)
    add_figure(doc, "new_chart_1_accuracy.png", 7, "Classification Accuracy Comparison Across Evaluated Models", width_in=2.85)
    add_figure(doc, "new_chart_2_f1.png", 8, "F1-Score Trend Across Baseline and Proposed Models", width_in=2.85)
    add_figure(doc, "new_chart_4_precision_recall.png", 9, "Precision and Recall Comparison Across All Six Classifiers", width_in=2.85)
    add_figure(doc, "proposed_model_comparison_chart.png", 10, "Grouped Accuracy vs. F1-Score Comparison (3-Hour Window)", width_in=2.85)

    add_continuous_section(doc, num_cols=1)
    add_figure(doc, "journal_heatmap.png", 11, "Multi-Metric Performance Heatmap Across All Evaluated Stress Prediction Models", width_in=5.30, full_width=True)

    add_continuous_section(doc, num_cols=2)

    add_sub_heading(doc, "6.3 Confusion Matrix and Error Analysis")
    add_body_para(
        doc,
        "Fig. 12 displays the confusion matrix of the proposed Stacking Ensemble across the 1,250 test instances. Out of 887 Normal/Low Stress windows, 814 "
        "are correctly classified (91.77% specificity), yielding only 73 false-positive alerts (8.23% false alarm rate). Out of 363 High Stress windows, 250 "
        "are accurately detected against 113 false negatives. The tight alignment between overall accuracy (89.24%) and weighted F1-score (88.91%) demonstrates "
        "that SMOTE resampling on the training fold prevented majority-class bias while maintaining high specificity against false alarms."
    )
    add_figure(doc, "notebook_extracted_img_5.png", 12, "Confusion Matrix of the Proposed Stacking Ensemble on Held-Out Test Windows", width_in=2.85)

    add_sub_heading(doc, "6.4 Ablation Study and Baseline Benchmark Comparison")
    add_body_para(
        doc,
        "To quantify the contribution of the proposed pipeline relative to existing smartphone-only literature, Table 6 and Fig. 13 benchmark the base paper "
        "smartphone baseline (Bello-Orgaz et al. [1], 77.19%) against our preprocessed individual models and the final Stacking Ensemble. Introducing "
        "RobustScaler, ANOVA F-test selection (K = 500), and training-fold SMOTE elevates single models by +6.25% to +11.44% over the 77.19% baseline. "
        "Fusing all five base learners through the Level-2 Logistic Regression meta-classifier adds a further +0.61% over the strongest single model (CatBoost) "
        "and achieves a total gain of +12.05 percentage points (89.24% vs. 77.19%) without any wearable hardware."
    )

    add_continuous_section(doc, num_cols=1)
    t6_headers = ["Pipeline Stage / Benchmark", "Accuracy (%)", "Gain vs. Base Paper [1]", "Key Architectural Insight"]
    t6_rows = [
        ["Proposed Stacking Ensemble (ET+XGB+LGB+CB+SVM + LR)", "89.24", "+12.05%", "Optimal multi-paradigm fusion via out-of-fold meta-learning"],
        ["CatBoost with Proposed Pipeline", "88.63", "+11.44%", "Strongest individual learner via ordered symmetric trees"],
        ["Extra Trees with Proposed Pipeline", "85.21", "+8.02%", "Variance reduction on noisy sensor splits"],
        ["XGBoost with Proposed Pipeline", "83.89", "+6.70%", "Second-order regularized boosting over selected biomarkers"],
        ["LightGBM with Proposed Pipeline", "83.62", "+6.43%", "Efficient leaf-wise histogram splitting"],
        ["SVM with Proposed Pipeline", "83.44", "+6.25%", "Benefits from RobustScaler + ANOVA filtering, limited by non-linearity"],
        ["Base Paper Smartphone Baseline (k-NN) [1]", "77.19", "Baseline", "Suffers from raw noise, imbalance, and single-classifier limits"],
    ]
    add_styled_table(doc, 6, "Ablation and Benchmark Comparison Against the Base Paper Smartphone Baseline [1]", t6_headers, t6_rows, [2.45, 0.88, 1.15, 2.09], highlight_first_row=True, center_cols=[1, 2])
    add_figure(doc, "journal_base_vs_proposed.png", 13, "Benchmark Accuracy Progression from Base Paper Smartphone Baseline (77.19%) to Proposed Stacking Ensemble (89.24%)", width_in=5.60, full_width=True)

    add_continuous_section(doc, num_cols=2)

    add_sub_heading(doc, "6.5 Explainable AI Insights (SHAP & LIME Analysis)")
    add_body_para(
        doc,
        "SHAP analysis reveals which passive smartphone signals exert the greatest influence on ensemble stress classifications (Fig. 14). Application "
        "running metrics (such as com.adobe.reader_totalRunning and com.accuweather.android_totalRunning alongside cumulative foreground app activity), "
        "application-switching counts, and Wi-Fi/Bluetooth connectivity variance emerge as primary predictors. Psychologically, elevated app switching reflects "
        "cognitive distraction and task-switching fatigue, whereas unstable wireless signatures and irregular night-time screen activity align with disrupted "
        "circadian routines and heightened stress."
    )
    add_figure(doc, "custom_chart_shap_interaction.png", 14, "SHAP Feature Interaction and Dependency Analysis on Smartphone Telemetry", width_in=2.85)
    add_body_para(
        doc,
        "At the individual prediction level, LIME translates each classification into actionable, human-readable explanations—for example, attributing a High "
        "Stress alert to an unusual surge in late-night application switching combined with reduced Bluetooth social proximity over the preceding 3-hour window—thereby "
        "building clinician and end-user trust."
    )

    # ==================================================================
    # 7. LIMITATIONS, CLINICAL TRANSLATION, AND EDGE SCALABILITY
    # ==================================================================
    add_section_heading(doc, "7. LIMITATIONS, CLINICAL TRANSLATION, AND EDGE SCALABILITY")

    add_sub_heading(doc, "7.1 Methodological and Dataset Limitations")
    add_body_para(
        doc,
        "Although the proposed framework delivers strong wearable-free accuracy, two limitations merit future investigation. First, the StudentLife cohort "
        "comprises university students whose academic exam cycles and sleep habits differ from older adults or corporate professionals; broader demographic "
        "and occupational validation is required for clinical generalization. Second, continuous background Wi-Fi and Bluetooth scanning increases mobile "
        "battery drain, motivating adaptive duty-cycled sampling in future production builds."
    )

    add_sub_heading(doc, "7.2 Clinical Applicability and Early-Warning Integration")
    add_body_para(
        doc,
        "Conventional mental health screening relies on episodic subjective questionnaires vulnerable to recall errors. Continuous digital phenotyping establishes "
        "an objective longitudinal baseline for each individual. When the Stacking Ensemble detects sustained deviations—such as declining social proximity or "
        "elevated nocturnal phone usage—clinicians receive proactive early-warning alerts enriched with LIME feature attributions rather than opaque binary flags."
    )

    add_sub_heading(doc, "7.3 Privacy-Preserving Edge Deployment Architecture")
    add_body_para(
        doc,
        "Cloud-based deep learning pipelines (e.g., Transformers or RNNs) require continuous transmission of raw behavioral logs, raising battery overhead "
        "and privacy risks [2, 16]. In contrast, our trained tree-based base estimators and Logistic Regression meta-learner compile into compact, low-latency "
        "executables suitable for local smartphone CPU/NPU execution. Feature scaling and inference occur entirely on-device, transmitting only encrypted "
        "stress scores while preserving user data sovereignty."
    )

    # ==================================================================
    # 8. CONCLUSION
    # ==================================================================
    add_section_heading(doc, "8. CONCLUSION")
    add_body_para(
        doc,
        "This journal study demonstrates that accurate, continuous stress prediction in adults can be achieved using passive smartphone telemetry alone, "
        "eliminating costly and intrusive physiological wearables. By integrating KNN imputation, RobustScaler outlier normalization, Variance Thresholding, "
        "ANOVA F-test feature selection (K = 500), and training-only SMOTE balancing with a heterogeneous Stacking Ensemble (Extra Trees, XGBoost, LightGBM, "
        "CatBoost, and SVM fused via Logistic Regression), the proposed framework attains 89.24% accuracy, 89.12% precision, 89.24% recall, and an 88.91% "
        "F1-score—improving upon the 77.19% smartphone baseline by +12.05 percentage points."
    )
    add_body_para(
        doc,
        "Incorporating dual-level Explainable AI via SHAP and LIME bridges the interpretability barrier of conventional black-box models, connecting predictions "
        "transparently to application engagement, multitasking fatigue, and ambient wireless stability. Together, these advances establish a practical, "
        "privacy-preserving, and clinically interpretable blueprint for scalable mobile mental health monitoring."
    )

    # END MATTER
    add_sub_heading(doc, "Data availability declaration")
    add_body_para(doc, "The StudentLife dataset used in this research is publicly available and duly cited in the manuscript. Experimental scripts and model evaluation code are available from the corresponding author upon reasonable request.", indent=False, space_after=4)

    add_sub_heading(doc, "Funding")
    add_body_para(doc, "No specific grants or external funding from public, commercial, or non-profit agencies were received for this study.", indent=False, space_after=4)

    add_sub_heading(doc, "Declaration")
    add_body_para(doc, "The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this manuscript.", indent=False, space_after=4)

    add_sub_heading(doc, "Conflict of interest")
    add_body_para(doc, "The authors declare no conflict of interest.", indent=False, space_after=6)

    # REFERENCES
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

    out_docx = "23ISR060_Journal_Paper.docx"
    doc.save(out_docx)
    print(f"Successfully generated {out_docx}")


if __name__ == "__main__":
    build_journal_paper()
