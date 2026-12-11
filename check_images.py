import zipfile
import xml.etree.ElementTree as ET

docx_file = 'Final_IEEE_Paper_V9.docx'

with zipfile.ZipFile(docx_file, 'r') as z:
    rels_data = z.read('word/_rels/document.xml.rels')
    doc_data = z.read('word/document.xml')

rels_root = ET.fromstring(rels_data)
rels = {}
for rel in rels_root:
    rels[rel.attrib['Id']] = rel.attrib['Target']

doc_root = ET.fromstring(doc_data)
# Namespace map
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

images = []
for p in doc_root.findall('.//w:p', ns):
    # Check if paragraph has an image
    blips = p.findall('.//a:blip', ns)
    if blips:
        for blip in blips:
            rId = blip.attrib.get(f"{{{ns['r']}}}embed")
            if rId and rId in rels:
                images.append(rels[rId])
    else:
        # Get text
        texts = p.findall('.//w:t', ns)
        text = ''.join(t.text for t in texts if t.text)
        if text.strip().startswith('Figure') or text.strip().startswith('Fig'):
            if images:
                print(f"Caption: {text.strip()} -> Image: {images[-1]}")
