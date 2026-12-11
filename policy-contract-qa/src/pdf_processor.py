import fitz

MAX_PDF_MB = 20

def extract_pages(pdf_bytes: bytes, filename: str):
    """Validate a PDF and extract selectable text with 1-based page metadata."""
    if not pdf_bytes:
        raise ValueError("The uploaded file is empty.")
    if len(pdf_bytes) > MAX_PDF_MB * 1024 * 1024:
        raise ValueError(f"PDF exceeds the {MAX_PDF_MB} MB upload limit.")
    if not pdf_bytes.startswith(b"%PDF"):
        raise ValueError("The uploaded file does not appear to be a valid PDF.")

    pages = []
    try:
        with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
            if doc.is_encrypted:
                raise ValueError("Password-protected PDFs are not supported.")
            for page_number, page in enumerate(doc, start=1):
                text = page.get_text("text").strip()
                if text:
                    pages.append({
                        "document": filename,
                        "page": page_number,
                        "text": text
                    })
    except fitz.FileDataError as exc:
        raise ValueError("Could not read this PDF. The file may be damaged.") from exc

    if not pages:
        raise ValueError("No selectable text was found. This may be a scanned PDF; OCR is required.")
    return pages
