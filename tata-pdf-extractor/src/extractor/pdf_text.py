from pdfminer.high_level import extract_text
from pathlib import Path
from .ocr import ocr_pdf_if_needed

def extract_text_from_pdf(pdf_path, min_len_for_ocr=None):
    """
    Extract text from a PDF. If very little text is found, try OCR fallback (if available).
    """
    from config import MIN_TEXT_LEN_FOR_OCR
    if min_len_for_ocr is None:
        min_len_for_ocr = MIN_TEXT_LEN_FOR_OCR

    pdf_path = Path(pdf_path)
    text = extract_text(str(pdf_path)) or ""
    if len(text.strip()) < min_len_for_ocr:
        # Try OCR
        ocr_text = ocr_pdf_if_needed(pdf_path)
        # Prefer the longer text
        if len(ocr_text.strip()) > len(text.strip()):
            return ocr_text
    return text
