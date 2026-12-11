import xml.etree.ElementTree as ET
import zipfile
import re

docx_path = 'Final_IEEE_Paper_V28.docx'
with zipfile.ZipFile(docx_path, 'r') as z:
    doc_xml = z.read('word/document.xml')
    rels_xml = z.read('word/_rels/document.xml.rels')

root = ET.fromstring(doc_xml)
rels_root = ET.fromstring(rels_xml)

rels = {}
for rel in rels_root:
    rels[rel.attrib.get('Id')] = rel.attrib.get('Target')

# Define namespaces
namespaces = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
}

for p in root.findall('.//w:p', namespaces):
    # Find text in this paragraph
    texts = p.findall('.//w:t', namespaces)
    p_text = "".join([t.text for t in texts if t.text])
    
    # Find images in this paragraph
    blips = p.findall('.//a:blip', namespaces)
    if blips or 'Fig' in p_text or 'Accuracy' in p_text or 'F1-Score' in p_text or 'Confusion Matrix' in p_text or 'SHAP' in p_text:
        print("Text:", p_text.encode('ascii', 'ignore').decode('ascii'))
        for blip in blips:
            embed = blip.attrib.get(f"{{{namespaces['r']}}}embed")
            if embed in rels:
                print(" -> Image:", rels[embed])
