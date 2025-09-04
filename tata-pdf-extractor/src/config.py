from pathlib import Path

# Columns in the exact order you requested
COLUMNS = [
    "Part No",
    "Machine No",
    "FP Max Left",
    "FP Max Right",
    "FU Max Left",
    "FU Max Right",
    "FP Left",
    "FP Right",
    "Pitch Line Runout",
    "Source File",
]

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_EXCEL = PROJECT_ROOT / "output" / "measurement_data.xlsx"

# Tweak this: if the text extracted from a PDF is shorter than this many characters,
# we will try OCR fallback automatically.
MIN_TEXT_LEN_FOR_OCR = 300
