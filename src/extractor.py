import fitz
import os

def extract_pdf_data(pdf_path, output_folder):
    doc = fitz.open(pdf_path)
    text_data = ""
    images = []

    os.makedirs("output/images", exist_ok=True)

    for page_num in range(len(doc)):
        page = doc[page_num]
        text_data += page.get_text()

        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)

            img_path = f"{output_folder}/page{page_num+1}_img{img_index}.png"
            with open(img_path, "wb") as f:
                f.write(base_image["image"])

            images.append(img_path)

    return text_data, images