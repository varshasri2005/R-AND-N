import docx
from docx.shared import Inches

doc = docx.Document('Final_IEEE_Paper_V9.docx')

for i, shape in enumerate(doc.inline_shapes):
    # Calculate aspect ratio
    aspect_ratio = shape.height / shape.width
    
    # We set width to 3.4 inches (IEEE column width is 3.5 minus margins)
    # For the overall architecture (first image), we could make it wider if it spans two columns,
    # but the docx is probably configured in a 2-column layout, and 3.4 is the safe maximum for 1 column.
    # Let's set everything to 3.4 inches first to ensure maximum readability within a column.
    
    target_width = 3.4
    
    # If it's the very first image (Overall Architecture), maybe 3.4 is enough to make it readable
    # since it was 2.2 before, 3.4 is a 50% size increase!
    if i == 0:
        target_width = 3.4
    
    shape.width = Inches(target_width)
    shape.height = Inches(target_width * aspect_ratio)

doc.save('Final_IEEE_Paper_V9.docx')
print("Images resized successfully.")
