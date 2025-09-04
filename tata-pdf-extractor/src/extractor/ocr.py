from pathlib import Path

def ocr_pdf_if_needed(pdf_path: Path) -> str:
    """
    Convert PDF pages to images then run Tesseract OCR. Returns empty string if dependencies are missing.
    Requires: poppler (for pdf2image) and tesseract installed on system PATH.
    """
    try:
        from pdf2image import convert_from_path
        import pytesseract
    except Exception:
        # Dependencies missing
        return ""

    try:
        pages = convert_from_path(str(pdf_path))
    except Exception:
        return ""

    text_parts = []
    for img in pages:
        try:
            page_text = pytesseract.image_to_string(img)
            text_parts.append(page_text or "")
        except Exception:
            pass
    return "\n".join(text_parts)
