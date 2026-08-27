import os
from dotenv import load_dotenv
from src.extract import extract_excel_data
from src.transform import transform_health_data
from src.load import load_to_mysql

# Load environment variables dari .env
load_dotenv()

def run_pipeline():
    print("=== PIPELINE ETL DIABETES DATASET STARTED ===")
    
    # Konfigurasi Path & Parameter
    FILE_PATH = os.path.join("data", "Data_Tugas_3.xlsx")
    SHEET_NAME = "2024.2"
    TABLE_NAME = "diabetes_metrics"
    
    DB_CONFIG = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': os.getenv('DB_PORT', '3306'),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'dbname': os.getenv('DB_NAME', 'health_db')
    }
    
    try:
        # 1. Extract
        raw_df = extract_excel_data(FILE_PATH, SHEET_NAME)
        
        # 2. Transform
        clean_df = transform_health_data(raw_df)
        
        # 3. Load
        load_to_mysql(clean_df, DB_CONFIG, TABLE_NAME)
        
        print("=== PIPELINE ETL SUCCESSFUL ===")
    except Exception as e:
        print(f"=== PIPELINE ETL FAILED: {e} ===")

if __name__ == "__main__":
    run_pipeline()