import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document('Final_IEEE_Paper_V28.docx')

# We need to find the old REFERENCES section and the blank lines.
# Looking at the dump:
# P[124] ends with '...adopt and trust.'
# P[125] is 'REFERENCES'
# P[126] to P[137] are references 1 to 12.
# P[138] to P[142] are blank lines.
# We will delete from the FIRST 'REFERENCES' up to the last blank line before the diagram.

in_old_refs = False
paragraphs_to_delete = []

for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'REFERENCES':
        # Check if this is the first references section (the bad one)
        # We can distinguish it by checking if it occurs before the diagrams.
        # The first references section is around index 125.
        if i < 140:
            in_old_refs = True
    
    if in_old_refs:
        paragraphs_to_delete.append(p)
        # If we hit an image or the diagram caption, stop deleting.
        if 'graphic' in p._element.xml or p.text.strip().startswith('Fig. Precision'):
            in_old_refs = False
            # Don't delete the diagram!
            paragraphs_to_delete.pop()

# Delete identified paragraphs
for p in paragraphs_to_delete:
    p._element.getparent().remove(p._element)

# Now find captions and insert explanations
explanation1 = "The Precision and Recall comparison chart demonstrates the robust performance of our models on the 3-hour stress prediction dataset. Stacking Ensemble achieves the highest precision (89.12%) and recall (89.24%), closely followed by CatBoost. This indicates that the proposed ensemble methodology not only minimizes false positives but also successfully identifies the majority of actual stress instances, which is critical for real-world continuous monitoring applications."

explanation2 = "This grouped bar chart highlights the Accuracy and F1-Score of all evaluated machine learning models. The Stacking Ensemble model outperforms the baseline algorithms with an accuracy of 89.24% and an F1-Score of 88.91%. The close proximity between accuracy and F1-score across models confirms that the dataset is well-balanced and the models generalize effectively without bias toward the majority class."

for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if text == 'Fig. Precision and Recall Comparison':
        new_p = p.insert_paragraph_before(text) # Just a placeholder
        new_p._element.getparent().remove(new_p._element) # Remove placeholder
        # Insert explanation after caption
        # python-docx doesn't have an insert_paragraph_after, so we insert before the NEXT paragraph
        if i + 1 < len(doc.paragraphs):
            exp_p = doc.paragraphs[i+1].insert_paragraph_before(explanation1)
            exp_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    elif text == 'Fig. Stress Level Prediction Model Comparison':
        if i + 1 < len(doc.paragraphs):
            exp_p = doc.paragraphs[i+1].insert_paragraph_before(explanation2)
            exp_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.save('Final_IEEE_Paper_V28.docx')
print("Document successfully refined: old references removed, blank lines removed, explanations added.")
