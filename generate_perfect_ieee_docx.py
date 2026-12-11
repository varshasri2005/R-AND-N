import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import re

def set_two_columns(section):
    sectPr = section._sectPr
    cols = sectPr.xpath('./w:cols')
    if not cols:
        cols = OxmlElement('w:cols')
        sectPr.append(cols)
    else:
        cols = cols[0]
    cols.set(qn('w:num'), '2')
    cols.set(qn('w:space'), '284')

with open('IEEE_Paper_Draft.md', 'r', encoding='utf-8') as f:
    lines = f.read().split('\n')

doc = Document()

# Force Normal Style completely
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(10)
font.color.rgb = RGBColor(0, 0, 0)

section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.left_margin = Inches(0.63)
section.right_margin = Inches(0.63)
section.top_margin = Inches(0.75)
section.bottom_margin = Inches(1.0)

def force_font(run, size=10, bold=False, italic=False):
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = bold
    run.italic = italic
    # Force Word to respect the font
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.xpath('./w:rFonts')
    if not rFonts:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    else:
        rFonts = rFonts[0]
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rFonts.set(qn('w:cs'), 'Times New Roman')

# Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_title.add_run("SMARTPHONE-BASED STRESS PREDICTION IN ADULTS USING STACKING ENSEMBLES AND EXPLAINABLE AI\n")
force_font(run, size=24, bold=True)
p_title.paragraph_format.space_after = Pt(12)

# Authors (Side-by-side table)
table = doc.add_table(rows=1, cols=2)
table.autofit = True
# Remove borders
for row in table.rows:
    for cell in row.cells:
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        tcBorders = OxmlElement('w:tcBorders')
        for border_name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
            border = OxmlElement(f'w:{border_name}')
            border.set(qn('w:val'), 'nil')
            tcBorders.append(border)
        tcPr.append(tcBorders)

# Left Author
cell_left = table.cell(0, 0)
p_left = cell_left.paragraphs[0]
p_left.alignment = WD_ALIGN_PARAGRAPH.CENTER
run_left = p_left.add_run("Varshasri K\n23ISR060\nDepartment of Computer Technology - PG\nKongu Engineering College\nPerundurai, Erode, Tamil Nadu, India")
force_font(run_left, size=11)

# Right Author
cell_right = table.cell(0, 1)
p_right = cell_right.paragraphs[0]
p_right.alignment = WD_ALIGN_PARAGRAPH.CENTER
run_right = p_right.add_run("Dr. C. Jamunadevi\nAssistant Professor (SLG), Department of CT-PG\nKongu Engineering College\nPerundurai, Erode, Tamil Nadu, India")
force_font(run_right, size=11)

doc.add_paragraph().paragraph_format.space_after = Pt(12)

new_section = doc.add_section(docx.enum.section.WD_SECTION.CONTINUOUS)
set_two_columns(new_section)

def add_heading(text, level=1):
    p = doc.add_paragraph()
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text.upper())
        force_font(run, size=10, bold=True)
    elif level == 2:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(text)
        force_font(run, size=10, italic=True)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)

def add_paragraph(text):
    is_bullet = False
    if text.startswith('* '):
        is_bullet = True
        text = text[2:].strip()
        
    p = doc.add_paragraph()
    if is_bullet:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.left_indent = Inches(0.25)
        text = chr(8226) + '  ' + text
    elif ' = ' in text and '(' in text and ')' in text and len(text) < 150:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Inches(0)
        # Collapse multiple spaces into one to avoid weird justification gaps if word still justifies it somehow
        text = ' '.join(text.split())
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.14)
        
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2])
            force_font(run, size=10, bold=True)
        else:
            run = p.add_run(part)
            force_font(run, size=10)

current_para = []
for line in lines[16:]:
    line = line.strip()
    if line == '---':
        continue
        
    if line == '':
        if current_para:
            p_text = ' '.join(current_para)
            if p_text.startswith('## '):
                add_heading(p_text[3:], level=1)
            elif p_text.startswith('### '):
                add_heading(p_text[4:], level=2)
            else:
                add_paragraph(p_text)
            current_para = []
    elif line.startswith('![') and '](' in line:
        # It's an image! Add previous paragraph first
        if current_para:
            p_text = ' '.join(current_para)
            if p_text.startswith('## '):
                add_heading(p_text[3:], level=1)
            elif p_text.startswith('### '):
                add_heading(p_text[4:], level=2)
            else:
                add_paragraph(p_text)
            current_para = []
            
        # Parse image
        match = re.search(r'!\[(.*?)\]\((.*?)\)', line)
        if match:
            caption = match.group(1)
            img_path = match.group(2).strip()
            
            # Clean path
            if img_path.startswith('c:/'):
                img_path = img_path.replace('/', '\\')
            
            try:
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run_img = p_img.add_run()
                run_img.add_picture(img_path, width=Inches(2.2)) # Fit in one column!
                
                # Add caption
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run_cap = p_cap.add_run(f"Fig. {caption}")
                force_font(run_cap, size=9, italic=True)
                p_cap.paragraph_format.space_after = Pt(12)
            except Exception as e:
                print(f"Could not add image: {img_path} - {e}")
    else:
        current_para.append(line)

if current_para:
    p_text = ' '.join(current_para)
    if p_text.startswith('## '):
        add_heading(p_text[3:], level=1)
    elif p_text.startswith('### '):
        add_heading(p_text[4:], level=2)
    else:
        add_paragraph(p_text)

doc.save('Final_IEEE_Paper_V5.docx')
print("[SUCCESS] Generated Final_IEEE_Paper_V5.docx")
