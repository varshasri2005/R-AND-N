import docx
doc = docx.Document('Final_IEEE_Paper_V22.docx')
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith('Fig.'):
        print(f"Line {i}: {p.text.strip()}")
