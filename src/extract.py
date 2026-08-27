import os
import pandas as pd

def extract_excel_data(file_path: str, sheet_name: str) -> pd.DataFrame:
    """Membaca file Excel dari path yang ditentukan."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File tidak ditemukan di path: {file_path}")
    
    print(f"[EXTRACT] Membaca data dari '{file_path}' (Sheet: {sheet_name})...")
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    print(f"[EXTRACT] Berhasil membaca {len(df)} baris data mentah.")
    return df