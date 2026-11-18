from pypdf import PdfReader

def extract_text_from_pdf(path):
    all_text = ""

    reader = PdfReader(path)
    for page in reader.pages:
        text = page.extract_text()
        if text:
            all_text += text + "\n"

    return all_text

def export_txt(text, path):
    with open(path, 'w', encoding="utf-8") as f:
        f.write(text)

