import pandas as pd

def transform_health_data(df: pd.DataFrame) -> pd.DataFrame:
    """Membersihkan dan menyesuaikan skema data sesuai tabel MySQL."""
    print("[TRANSFORM] Memulai pembersihan dan transformasi data...")
    
    # 1. Select fitur utama (mengabaikan kolom legenda Unnamed)
    target_columns = ['Y', 'AGE', 'LDL', 'HDL', 'TCH', 'LTG', 'GLU']
    df_clean = df[target_columns].copy()
    
    # 2. Rename kolom agar sesuai skema MySQL
    rename_mapping = {
        'Y': 'y_target',
        'AGE': 'age',
        'LDL': 'ldl',
        'HDL': 'hdl',
        'TCH': 'tch',
        'LTG': 'ltg',
        'GLU': 'glu'
    }
    df_clean.rename(columns=rename_mapping, inplace=True)
    
    # 3. Handling Null values
    initial_count = len(df_clean)
    df_clean.dropna(inplace=True)
    if len(df_clean) < initial_count:
        print(f"[TRANSFORM] Menghapus {initial_count - len(df_clean)} baris yang memiliki nilai null.")
        
    # 4. Validasi Tipe Data
    df_clean['y_target'] = df_clean['y_target'].astype(int)
    df_clean['age'] = df_clean['age'].astype(int)
    df_clean['hdl'] = df_clean['hdl'].astype(int)
    df_clean['glu'] = df_clean['glu'].astype(int)
    df_clean['ldl'] = df_clean['ldl'].astype(float)
    df_clean['tch'] = df_clean['tch'].astype(float)
    df_clean['ltg'] = df_clean['ltg'].astype(float)
    
    print(f"[TRANSFORM] Transformasi selesai. {len(df_clean)} baris siap diproses.")
    return df_clean