import fitz

doc = fitz.open(r"c:\Users\DELL\OneDrive\Desktop\R and D\SMARTPHONES1.pdf")
print(f"Total pages: {len(doc)}")
count = 0
for i in range(len(doc)):
    for img in doc.get_page_images(i):
        xref = img[0]
        base_image = doc.extract_image(xref)
        img_ext = base_image["ext"]
        img_bytes = base_image["image"]
        with open(f"extracted_img_{count}.{img_ext}", "wb") as f:
            f.write(img_bytes)
        print(f"Saved extracted_img_{count}.{img_ext}")
        count += 1
print(f"Total images found: {count}")
