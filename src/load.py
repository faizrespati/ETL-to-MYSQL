import pandas as pd
from sqlalchemy import create_engine

def load_to_mysql(df: pd.DataFrame, db_config: dict, table_name: str):
    """Mengunggah DataFrame ke tabel MySQL."""
    print(f"[LOAD] Menghubungkan ke MySQL database '{db_config['dbname']}'...")
    
    # Format URI MySQL: mysql+pymysql://user:password@host:port/dbname
    user = db_config['user']
    password = db_config['password']
    host = db_config['host']
    port = db_config['port']
    dbname = db_config['dbname']
    
    conn_str = f"mysql+pymysql://{user}:{password}@{host}:{port}/{dbname}"
    engine = create_engine(conn_str)
    
    try:
        df.to_sql(name=table_name, con=engine, if_exists='append', index=False)
        print(f"[LOAD] Sukses mengunggah {len(df)} baris data ke tabel '{table_name}'.")
    except Exception as e:
        print(f"[LOAD ERROR] Gagal mengunggah data: {e}")
        raise e