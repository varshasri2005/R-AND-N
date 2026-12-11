import fitz

doc = fitz.open(r"c:\Users\DELL\OneDrive\Desktop\R and D\SMARTPHONES1.pdf")
for i, page in enumerate(doc):
    text = page.get_text()
    if 'Figure' in text or 'Fig' in text or 'Architecture' in text or 'Accuracy' in text:
        print(f"--- Page {i+1} ---")
        lines = text.split('\n')
        for line in lines:
            if 'Figure' in line or 'Fig' in line or 'Architecture' in line or 'Accuracy' in line:
                print(line)
