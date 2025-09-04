import argparse
import os
from extractor import pdf_text, ocr, parser, io_utils

def process_file(file_path, excel_path):
    print(f"Processing: {file_path}")
    text = pdf_text.extract_text_from_pdf(file_path)

    if not text.strip():
        print(" -> No text found, trying OCR...")
        text = ocr.ocr_pdf(file_path)

    data = parser.parse_report(text)
    data["Source File"] = os.path.basename(file_path)

    io_utils.append_to_excel(excel_path, data)

def main():
    parser_arg = argparse.ArgumentParser(description="Extract Tata Motors measurement data from PDFs")
    parser_arg.add_argument("--folder", type=str, help="Folder containing PDFs", default=None)
    parser_arg.add_argument("--files", nargs="*", help="Specific PDF files to process", default=None)
    args = parser_arg.parse_args()

    excel_path = os.path.join("output", "measurement_data.xlsx")
    os.makedirs("output", exist_ok=True)

    files_to_process = []
    if args.folder:
        for root, _, files in os.walk(args.folder):
            for f in files:
                if f.lower().endswith(".pdf"):
                    files_to_process.append(os.path.join(root, f))
    if args.files:
        files_to_process.extend(args.files)

    if not files_to_process:
        print("No PDF files found.")
        return

    for f in files_to_process:
        process_file(f, excel_path)

    print(f"✅ Extraction finished. Data saved in {excel_path}")

if __name__ == "__main__":
    main()
