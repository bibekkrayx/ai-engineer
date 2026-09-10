from PyPDF2 import PdfReader


def extract_text_from_pdf(file_path: str) -> dict:
    reader = PdfReader(file_path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    return {
        "text": text,
        "page_count": len(reader.pages),
        "word_count": len(text.split()),
    }


def extract_text_from_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
