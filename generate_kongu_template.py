import os
from docx import Document
from docx.shared import Mm, Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_kongu_template(output_path):
    doc = Document()
    
    # 1. Page Dimensions and Margin
    # A4 size: 210mm x 297mm
    for section in doc.sections:
        section.page_width = Mm(210)
        section.page_height = Mm(297)
        section.top_margin = Mm(30)
        section.bottom_margin = Mm(25)
        section.left_margin = Mm(35)
        section.right_margin = Mm(20)
        
    # 2. General Style Updates
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    paragraph_format = style.paragraph_format
    paragraph_format.line_spacing = 1.5

    def add_heading_centered(text, bold=True, size=14):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.bold = bold
        run.font.size = Pt(size)
        return p

    def add_page_break():
        doc.add_page_break()

    # Cover Page & Title Page
    doc.add_paragraph("\n\n\n") # Spacing from top
    add_heading_centered("TITLE OF PROJECT REPORT", bold=True, size=16)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    
    add_heading_centered("A PROJECT REPORT", bold=True, size=14)
    doc.add_paragraph()
    
    add_heading_centered("Submitted by", bold=False, size=12)
    doc.add_paragraph()
    
    add_heading_centered("NAME OF THE CANDIDATE(s)", bold=True, size=14)
    add_heading_centered("Register Number", bold=True, size=12)
    doc.add_paragraph()
    
    add_heading_centered("in partial fulfilment of the requirements", bold=True, size=12).runs[0].italic = True
    add_heading_centered("for the award of the degree of", bold=True, size=12).runs[0].italic = True
    doc.add_paragraph()
    
    add_heading_centered("BACHELOR OF ENGINEERING", bold=True, size=16)
    doc.add_paragraph()
    
    add_heading_centered("IN", bold=True, size=16)
    doc.add_paragraph()
    
    add_heading_centered("XXXXXXXXXXXXXXX", bold=True, size=16) # Department name
    doc.add_paragraph()
    
    add_heading_centered("DEPARTMENT OF ___________________", bold=True, size=16)
    doc.add_paragraph()
    doc.add_paragraph()
    
    add_heading_centered("KONGU ENGINEERING COLLEGE", bold=True, size=16)
    add_heading_centered("(Autonomous)", bold=True, size=12)
    add_heading_centered("PERUNDURAI ERODE - 638 060", bold=True, size=14)
    add_heading_centered("MONTH YEAR", bold=True, size=16)
    
    add_page_break()
    
    # Bonafide Certificate
    add_heading_centered("DEPARTMENT OF XXXXXX ENGINEERING", bold=True, size=14)
    add_heading_centered("KONGU ENGINEERING COLLEGE", bold=True, size=14)
    add_heading_centered("(Autonomous)", bold=True, size=14)
    add_heading_centered("PERUNDURAI ERODE - 638060", bold=True, size=12)
    add_heading_centered("MONTH YEAR", bold=True, size=12)
    doc.add_paragraph()
    
    add_heading_centered("BONAFIDE CERTIFICATE", bold=True, size=14)
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run("This is to certify that the project report entitled ____________________________ is the bonafide record of project work done by __________________(name of the candidate) (Register no: __________ ) in partial fulfilment of the requirements for the award of the Degree of Bachelor of Engineering in ___________of Anna university Chennai during the year 20xx - 20xx.")
    run.font.size = Pt(12)
    doc.add_paragraph("\n\n")
    
    p = doc.add_paragraph()
    p.add_run("SUPERVISOR\t\t\t\t\tHEAD OF THE DEPARTMENT\n").bold = True
    p.add_run("\t\t\t\t\t\t(Signature with seal)").bold = True
    doc.add_paragraph("Date:\n")
    doc.add_paragraph("Submitted for the end semester viva voce examination held on ___________\n\n")
    p = doc.add_paragraph()
    p.add_run("INTERNAL EXAMINER\t\t\tEXTERNAL EXAMINER").bold = True
    
    add_page_break()
    
    # Declaration
    add_heading_centered("DEPARTMENT OF XXXXXX ENGINEERING", bold=True, size=14)
    add_heading_centered("KONGU ENGINEERING COLLEGE", bold=True, size=14)
    add_heading_centered("(Autonomous)", bold=True, size=14)
    add_heading_centered("PERUNDURAI ERODE - 638060", bold=True, size=12)
    add_heading_centered("MONTH YEAR", bold=True, size=12)
    doc.add_paragraph()
    
    add_heading_centered("DECLARATION", bold=True, size=14)
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run("We affirm that the Project Report titled ……………............ (TITLE OF THE PROJECT) being submitted in partial fulfilment of the requirements for the award of Bachelor of Engineering is the original work carried out by us. It has not formed the part of any other project report or dissertation on the basis of which a degree or award was conferred on an earlier occasion on this or any other candidate.")
    
    doc.add_paragraph("\n\n\n")
    p = doc.add_paragraph()
    p.add_run("\t\t\t\t\t(Signature of the candidate)\n")
    p.add_run("Date:\t\t\t\t\tNAME OF THE CANDIDATE(S)\n").bold = True
    p.add_run("\t\t\t\t\t(Reg. No.:-----------)").bold = True
    
    doc.add_paragraph("\n\n")
    doc.add_paragraph("I certify that the declaration made by the above candidates is true to the best of my knowledge.\n\n\n")
    doc.add_paragraph("Date:\t\t\t\t\tName and Signature of the Supervisor with seal")
    
    add_page_break()
    
    # Abstract
    add_heading_centered("ABSTRACT", bold=True, size=14)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.add_run("[Type your abstract here. It should be an essay type of narrative not exceeding 600 words, outlining the problem, the methodology used for tackling it and a summary of the findings.]")
    add_page_break()
    
    # Acknowledgement
    add_heading_centered("ACKNOWLEDGEMENT", bold=True, size=14)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.add_run("We express our sincere thanks and gratitude to ………… our beloved Correspondent and all other philanthropic trust members Kongu Vellalar Institute of Technology Trust who have always encouraged us in the academic and co-curricular activities.\n\n")
    p.add_run("I am grateful to ……………. for giving me an opportunity to learn new skills and technologies and enhance my knowledge by providing the necessary infrastructure.")
    add_page_break()
    
    # Table of Contents
    add_heading_centered("TABLE OF CONTENTS", bold=True, size=14)
    doc.add_paragraph("[Table of Contents goes here]")
    add_page_break()
    
    # List of Tables
    add_heading_centered("LIST OF TABLES", bold=True, size=14)
    doc.add_paragraph("TABLE NO.\t\tTABLE NAME\t\t\tPAGE NO.")
    add_page_break()
    
    # List of Figures
    add_heading_centered("LIST OF FIGURES", bold=True, size=14)
    doc.add_paragraph("FIGURE NO.\t\tFIGURE NAME\t\t\tPAGE NO.")
    add_page_break()
    
    # List of Abbreviations
    add_heading_centered("LIST OF ABBREVIATIONS", bold=True, size=14)
    doc.add_paragraph("[List goes here]")
    add_page_break()
    
    # Chapter 1
    doc.add_paragraph("\n\n\n\n") # 50mm down
    add_heading_centered("CHAPTER 1", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("INTRODUCTION", bold=True, size=14)
    doc.add_paragraph("\n\n") # 4 spaces below
    
    doc.add_paragraph("1.1 GENERAL\n")
    doc.add_paragraph("[Start writing your chapter content here. First letter of text starting 20mm inside from left hand margin]")
    
    # Save document
    doc.save(output_path)

if __name__ == "__main__":
    import sys
    create_kongu_template("Kongu_Project_Format_Template.docx")
    print("Template created successfully as 'Kongu_Project_Format_Template.docx'")
