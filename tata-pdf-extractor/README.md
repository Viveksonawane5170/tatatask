# Tata Motors PDF Extractor

Extracts specific measurements from **Tooth to Tooth** inspection PDFs and appends them, row by row, into **one single Excel file**.

**Captured fields (columns):**
- Part No
- Machine No
- FP Max Left
- FP Max Right
- FU Max Left
- FU Max Right
- FP Left
- FP Right
- Pitch Line Runout
- (extra) Source File (for traceability)

Output Excel path (default): `output/measurement_data.xlsx`

---

## 1) Setup

```bash
# (Recommended) Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

> The script will extract text directly from PDFs using **pdfminer.six**.  
> If a PDF is image-based (scanned), the script will **automatically fall back to OCR**
> using **pytesseract + pdf2image** (optional). For OCR you need:
>
> - **Tesseract** installed and available in PATH. Download from your OS package manager or https://tesseract-ocr.github.io/ .
> - **Poppler** for `pdf2image` to convert PDF pages to images. On Windows install Poppler and add `bin` to PATH; on macOS `brew install poppler`; on Linux use your package manager.
>
> The script will try text extraction first, and only run OCR if it detects very little text.

---

## 2) How to run

### Option A — Pass files
```bash
python src/main.py --files data/input/file1.pdf data/input/file2.pdf
```

### Option B — Process all PDFs inside a folder
```bash
python src/main.py --folder data/input
```

### Option C — Mixed (files + folder)
```bash
python src/main.py --folder data/input --files other.pdf
```

The script **always appends** to `output/measurement_data.xlsx`.  
If the file does not exist yet, it will be created with the correct header order.

---

## 3) Notes on parsing

This parser is designed for reports similar to the provided **TATA Motors "Tooth to Tooth"** layout.  
It searches lines and robustly pulls numbers for these rows/labels (case-insensitive):

- `fp max`  → **FP Max Left / FP Max Right**
- `fu max`  → **FU Max Left / FU Max Right**
- `total index error... fp` (e.g., `T. S. Total Index Error Fp`) → **FP Left / FP Right**
- `pitch line run out` / `runout` → **Pitch Line Runout**

`Part No` is taken from the header (e.g., `Part No.: L3407_294_56...`).  
`Machine No` is read from either `Machine No:` or `Cust./Mach. No:`.

If a field is missing, it will be stored as blank in Excel (so your column order stays intact).

---

## 4) Re-running / multiple batches

Just run the script again with new PDFs. It will **append new rows** to the same Excel file.  
No new files are created; we only maintain **one** Excel output.

---

## 5) Troubleshooting

- If you get no values for a scanned PDF, verify that Tesseract and Poppler are installed and visible on PATH.
- If your report uses slightly different labels, update `src/extractor/parser.py` to add or tweak token keywords.
- If you want to change the output file path or column order, edit `src/config.py`.

---

## 6) License

MIT (do whatever you want).

