import docx
from docx import Document
from docx.shared import Pt, Inches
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
    cols.set(qn('w:space'), '284') # Spacing between columns

# Load markdown text
with open('Final_Research_Paper_IEEE_Structure.md', 'r', encoding='utf-8') as f:
    lines = f.read().split('\n')

doc = Document()

# Set base styles
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(10)

# Margins
section = doc.sections[0]
section.left_margin = Inches(0.75)
section.right_margin = Inches(0.75)
section.top_margin = Inches(0.75)
section.bottom_margin = Inches(1.0)

# Process title and authors (Single Column)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Smartphone-Based Student Stress Prediction Using Machine Learning and Explainable Artificial Intelligence (XAI)\n")
run.bold = True
run.font.size = Pt(14)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Varshasri K\nDepartment of Computer Technology - PG\nKongu Engineering College\nPerundurai, Erode, Tamil Nadu, India\n23ISR060\n\nDr. C. Jamunadevi\nAssistant Professor (SLG), Department of CT-PG\nKongu Engineering College\nPerundurai, Erode, Tamil Nadu, India")
run.font.size = Pt(10)

# Create a new continuous section for the two-column layout
new_section = doc.add_section(docx.enum.section.WD_SECTION.CONTINUOUS)
set_two_columns(new_section)

# Process the rest of the markdown
current_para = []
skip_mode = False

for line in lines:
    line = line.strip()
    if line.startswith('# Smartphone-Based') or line.startswith('**Varshasri K**') or line.startswith('Department') or line.startswith('Kongu') or line.startswith('Perundurai') or line.startswith('23ISR060') or line.startswith('**Dr. C. Jamunadevi**') or line.startswith('Assistant Professor'):
        continue # Already added manually above
    if line == '---':
        continue
        
    if line == '':
        if current_para:
            p_text = ' '.join(current_para)
            if p_text.startswith('## '):
                # Heading 1
                heading_text = p_text[3:].upper()
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = p.add_run(heading_text)
                run.bold = True
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                
            elif p_text.startswith('### '):
                # Heading 2
                heading_text = p_text[4:]
                p = doc.add_paragraph()
                run = p.add_run(heading_text)
                run.italic = True
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                
            else:
                # Normal paragraph
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                # Simple bold parsing
                parts = re.split(r'(\*\*.*?\*\*)', p_text)
                for part in parts:
                    if part.startswith('**') and part.endswith('**'):
                        run = p.add_run(part[2:-2])
                        run.bold = True
                    else:
                        p.add_run(part)
            current_para = []
    else:
        current_para.append(line)

# Handle last paragraph if any
if current_para:
    p_text = ' '.join(current_para)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    parts = re.split(r'(\*\*.*?\*\*)', p_text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2])
            run.bold = True
        else:
            p.add_run(part)

doc.save('My_Project_IEEE_Paper.docx')
print("[SUCCESS] Created My_Project_IEEE_Paper.docx")
