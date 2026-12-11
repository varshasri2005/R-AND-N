# ==============================================================================
# RESEARCH PAPER MANUSCRIPT PDF GENERATOR
# Compiles Final_Research_Paper_Manuscript.md to a publication-ready PDF.
# ==============================================================================

import re
import os
from fpdf import FPDF

class ManuscriptPDF(FPDF):
    def header(self):
        # Top running header for academic papers
        self.set_font('Times', 'I', 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, "Biomedical Signal Processing and Control", align='L')
        self.ln(5)
        # Horizontal line
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(5)

    def footer(self):
        # Page numbering at center footer
        self.set_y(-15)
        self.set_font('Times', 'I', 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"{self.page_no()}", align='C')

def clean_path(p):
    p = p.strip()
    if p.startswith('/') or p.startswith('\\'):
        p = p[1:]
    return os.path.normpath(p)

def sanitize_text(text):
    replacements = {
        '\u2013': '-', '\u2014': '--', '\u201c': '"', '\u201d': '"',
        '\u2018': "'", '\u2019': "'", '\u2212': '-', '\u00d7': 'x',
        '\u22c5': '*', '\u03bc': 'mu', '\u03c3': 'sigma', '\u03b5': 'epsilon',
    }
    for unicode_char, ascii_char in replacements.items():
        text = text.replace(unicode_char, ascii_char)
    return text.encode('latin-1', 'replace').decode('latin-1')

def render_blocks(pdf, lines):
    idx = 0
    in_abstract = False
    in_table = False
    table_data = []

    while idx < len(lines):
        line = lines[idx].strip()
        
        # 1. Skip dividers/empty lines
        if not line or line.startswith('---'):
            if in_table and table_data:
                render_table(pdf, table_data)
                in_table = False
                table_data = []
            idx += 1
            continue

        # 2. Check for Headings
        if line.startswith('# '):
            title_text = sanitize_text(line.replace('# ', ''))
            pdf.ln(5)
            pdf.set_font('Times', 'B', 18)
            pdf.multi_cell(0, 8, title_text, align='C')
            
            # Author placeholder block for Elsevier style
            pdf.ln(5)
            pdf.set_font('Times', '', 11)
            authors = "First Author\u00b9*, Second Author\u00b2, Third Author\u00b9"
            pdf.multi_cell(0, 6, sanitize_text(authors), align='C')
            pdf.ln(2)
            
            pdf.set_font('Times', 'I', 9)
            affiliations = "1. Department of Computer Science, University of Technology\n2. School of Medicine, Health Institute"
            pdf.multi_cell(0, 5, sanitize_text(affiliations), align='C')
            pdf.ln(8)
            
        elif line.startswith('## '):
            if in_table and table_data:
                render_table(pdf, table_data)
                in_table = False
                table_data = []
            
            heading_text = sanitize_text(line.replace('## ', ''))
            if heading_text.lower() == 'abstract':
                in_abstract = True
                # Draw a line before abstract
                pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + pdf.epw, pdf.get_y())
                pdf.ln(4)
                pdf.set_font('Times', 'B', 10)
                pdf.cell(0, 6, "A B S T R A C T", ln=1, align='L')
                pdf.ln(2)
            else:
                in_abstract = False
                pdf.ln(5)
                pdf.set_font('Times', 'B', 11)
                pdf.cell(0, 6, heading_text, ln=1)
                pdf.ln(1)
                
        elif line.startswith('### '):
            if in_table and table_data:
                render_table(pdf, table_data)
                in_table = False
                table_data = []
            
            subheading_text = sanitize_text(line.replace('### ', ''))
            pdf.ln(3)
            pdf.set_font('Times', 'BI', 10)
            pdf.cell(0, 6, subheading_text, ln=1)
            pdf.ln(1)

        # 3. Check for Figures
        elif line.startswith('![') and '](' in line:
            if in_table and table_data:
                render_table(pdf, table_data)
                in_table = False
                table_data = []
            
            match = re.search(r'!\[(.*?)\]\((.*?)\)', line)
            if match:
                caption = sanitize_text(match.group(1))
                img_path = clean_path(match.group(2))
                
                pdf.ln(4)
                if os.path.exists(img_path):
                    space_left = pdf.h - pdf.get_y() - 20
                    if space_left < 60:
                        pdf.add_page()
                    
                    try:
                        print(f"[IMAGE] Embedding: {img_path}")
                        # Make images smaller (e.g., half the page width or max 80mm) and center them
                        img_width = min(pdf.epw * 0.6, 90) 
                        x_centered = pdf.get_x() + (pdf.epw - img_width) / 2
                        pdf.image(img_path, x=x_centered, w=img_width)
                        pdf.ln(2)
                        pdf.set_font('Times', 'I', 9)
                        pdf.multi_cell(0, 4, f"Fig: {caption}", align='C')
                        pdf.ln(4)
                    except Exception as img_err:
                        print(f"[WARNING] Image load failed: {img_err}")
                        pdf.set_font('Times', 'B', 9)
                        pdf.cell(0, 5, f"[IMAGE LOAD ERROR: {caption}]", ln=1)
                else:
                    print(f"[WARNING] Image path not found: {img_path}")
                    pdf.set_font('Times', 'B', 9)
                    pdf.cell(0, 5, f"[FIGURE NOT FOUND: {caption}]", ln=1)

        # 4. Check for Tables
        elif line.startswith('|'):
            in_table = True
            cells = [c.strip() for c in line.split('|')[1:-1]]
            if not all(re.match(r'^[\s:-]+$', c) for c in cells):
                table_data.append(cells)

        # 5. Check for Lists
        elif line.startswith('* ') or line.startswith('- '):
            if in_table and table_data:
                render_table(pdf, table_data)
                in_table = False
                table_data = []
            
            list_text = line[2:]
            pdf.set_font('Times', '', 10)
            
            # Using current x coordinate and adding an offset for bullets
            current_x = pdf.get_x()
            pdf.set_x(current_x + 5)
            pdf.cell(5, 5, chr(149), ln=0)
            
            clean_list_text = sanitize_text(re.sub(r'\[(.*?)\]\(.*?\)', r'\1', list_text))
            
            # Reduce width because of the bullet offset
            pdf.multi_cell(pdf.epw - 10, 5, clean_list_text)
            pdf.ln(1)
            pdf.set_x(current_x)

        # 6. Check for Regular Text Paragraphs
        else:
            if in_table and table_data:
                render_table(pdf, table_data)
                in_table = False
                table_data = []
            
            clean_line = sanitize_text(line.replace('**', ''))
            clean_line = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', clean_line)
            
            if in_abstract:
                pdf.set_font('Times', 'B', 9)
                pdf.multi_cell(0, 5, clean_line, align='J')
                pdf.ln(1.5)
            else:
                pdf.set_font('Times', '', 10)
                pdf.multi_cell(0, 5, clean_line, align='J')
                pdf.ln(2)

        idx += 1

    if in_table and table_data:
        render_table(pdf, table_data)
        
    if in_abstract:
        # End of abstract line
        pdf.ln(2)
        pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + pdf.epw, pdf.get_y())
        pdf.ln(6)


def compile_markdown_to_pdf(md_path, pdf_path):
    print(f"[INFO] Reading manuscript: {md_path}...")
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Initialize FPDF
    pdf = ManuscriptPDF(orientation='P', unit='mm', format='A4')
    pdf.set_margins(18, 20, 18)
    pdf.add_page()
    
    lines = content.split('\n')
    
    # 2-Pass Parser: Separate Front Matter and Body
    front_matter = []
    body_matter = []
    
    in_front = True
    for line in lines:
        if in_front:
            # Body starts at the first H2 that is not 'abstract' (or 'keywords' if we had them)
            if line.startswith('## ') and 'abstract' not in line.lower():
                in_front = False
                body_matter.append(line)
            else:
                front_matter.append(line)
        else:
            body_matter.append(line)

    # Render Front Matter (Single Column)
    render_blocks(pdf, front_matter)

    # Render Main Body (Two Columns)
    try:
        with pdf.text_columns(ncols=2, gutter=8):
            render_blocks(pdf, body_matter)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("[WARNING] FPDF2 columns context manager not found or failed. Falling back to single column.")
        render_blocks(pdf, body_matter)

    print("[INFO] Writing output PDF: " + pdf_path + "...")
    pdf.output(pdf_path)
    print("[OK] PDF generated successfully!")

def render_table(pdf, table_data):
    if not table_data:
        return
    
    pdf.ln(2)
    cols_num = len(table_data[0])
    avail_width = pdf.epw
    col_width = avail_width / cols_num

    widths = [col_width] * cols_num
    if cols_num == 3: 
        widths = [avail_width * 0.25, avail_width * 0.35, avail_width * 0.40]
    elif cols_num == 6: 
        widths = [avail_width * 0.36, avail_width * 0.12, avail_width * 0.13, avail_width * 0.12, avail_width * 0.15, avail_width * 0.12]
    elif cols_num == 2: 
        widths = [avail_width * 0.50, avail_width * 0.50]

    for r_idx, row in enumerate(table_data):
        if r_idx == 0:
            pdf.set_font('Times', 'B', 8.5)
        else:
            pdf.set_font('Times', '', 8.5)
            
        max_h = 5
        for c_idx, cell in enumerate(row):
            w = widths[c_idx] if c_idx < len(widths) else col_width
            clean_cell = sanitize_text(cell)
            pdf.cell(w, max_h, clean_cell, border=1, ln=(1 if c_idx == len(row) - 1 else 0), align='C')
            
    pdf.ln(3)

if __name__ == '__main__':
    md = r'c:\Users\DELL\OneDrive\Desktop\R and D\Final_Research_Paper_Manuscript.md'
    pdf = r'c:\Users\DELL\OneDrive\Desktop\R and D\Final_Research_Paper_Manuscript.pdf'
    compile_markdown_to_pdf(md, pdf)
