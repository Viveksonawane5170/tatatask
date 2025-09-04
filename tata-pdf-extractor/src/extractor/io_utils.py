from pathlib import Path
import pandas as pd

def append_row_to_excel(row_dict, excel_path: Path, columns):
    excel_path = Path(excel_path)
    excel_path.parent.mkdir(parents=True, exist_ok=True)

    if excel_path.exists():
        df = pd.read_excel(excel_path)
    else:
        df = pd.DataFrame(columns=columns)

    # Ensure every requested column exists
    for c in columns:
        if c not in df.columns:
            df[c] = None

    # Reorder columns
    df = df[columns]

    # Prepare new row
    new_row = {c: row_dict.get(c, None) for c in columns}
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

    # Save back
    df.to_excel(excel_path, index=False)
